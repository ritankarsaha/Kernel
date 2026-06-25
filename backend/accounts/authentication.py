import jwt
from django.conf import settings
from rest_framework import authentication, exceptions

from .models import User, UserProfile

# Module-level JWKS client — lazily initialised, caches keys in memory.
_jwks_client = None


def _get_jwks_client():
    global _jwks_client
    if _jwks_client is None and settings.SUPABASE_JWKS_URL:
        _jwks_client = jwt.PyJWKClient(
            settings.SUPABASE_JWKS_URL,
            cache_keys=True,
            lifespan=3600,  # re-fetch keys at most once per hour
        )
    return _jwks_client


class SupabaseJWTAuthentication(authentication.BaseAuthentication):
    """Verify Supabase-issued JWTs.

    Supabase migrated from HS256 (legacy shared secret) to ES256 (asymmetric
    EC key) in 2025. This class handles both:
      - ES256 tokens  → verified via JWKS endpoint (new sessions)
      - HS256 tokens  → verified via legacy JWT secret (old sessions)

    On first call for a new Supabase user:
      - Tries to match by supabase_id
      - Falls back to email match (migrates existing users)
      - Creates a new Django User if neither matches
    """

    def authenticate(self, request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        if not auth_header.startswith('Bearer '):
            return None

        token = auth_header.split(' ', 1)[1].strip()
        if not token:
            return None

        try:
            payload = self._decode(token)
        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed('Token has expired.')
        except jwt.InvalidTokenError as exc:
            raise exceptions.AuthenticationFailed(f'Invalid token: {exc}')

        supabase_uid = payload.get('sub')
        if not supabase_uid:
            raise exceptions.AuthenticationFailed('Token missing sub claim.')

        email = payload.get('email', '')
        user_meta = payload.get('user_metadata', {}) or {}

        user = self._get_or_create_user(supabase_uid, email, user_meta)
        return (user, payload)

    def authenticate_header(self, request):
        return 'Bearer'

    def _decode(self, token: str) -> dict:
        """Decode and verify the token, trying ES256 first then HS256."""
        header = jwt.get_unverified_header(token)
        alg = header.get('alg', 'HS256')

        if alg == 'ES256':
            client = _get_jwks_client()
            if not client:
                raise jwt.InvalidTokenError('JWKS URL not configured.')
            signing_key = client.get_signing_key_from_jwt(token)
            return jwt.decode(
                token,
                signing_key.key,
                algorithms=['ES256'],
                options={'verify_aud': False},
            )

        # Legacy HS256 path — kept for old sessions still in circulation
        if not settings.SUPABASE_JWT_SECRET:
            raise jwt.InvalidTokenError('JWT secret not configured.')
        return jwt.decode(
            token,
            settings.SUPABASE_JWT_SECRET,
            algorithms=['HS256'],
            options={'verify_aud': False},
        )

    def _get_or_create_user(self, supabase_uid: str, email: str, user_meta: dict) -> User:
        # Fast path: already linked
        try:
            return User.objects.get(supabase_id=supabase_uid)
        except User.DoesNotExist:
            pass

        # Migration path: existing user with same email
        if email:
            try:
                user = User.objects.get(email=email)
                user.supabase_id = supabase_uid
                user.save(update_fields=['supabase_id'])
                return user
            except User.DoesNotExist:
                pass

        # New user — auto-provision
        username = self._unique_username(user_meta.get('username') or email)
        # full_name comes from OAuth providers (Google/GitHub); first/last from our forms
        full_name = user_meta.get('full_name', '')
        user = User.objects.create(
            email=email,
            username=username,
            supabase_id=supabase_uid,
            first_name=user_meta.get('first_name') or (full_name.split(' ')[0] if full_name else ''),
            last_name=user_meta.get('last_name') or (' '.join(full_name.split(' ')[1:]) if full_name else ''),
            college=user_meta.get('college', ''),
            graduation_year=user_meta.get('graduation_year') or None,
            github_username=user_meta.get('github_username', ''),
        )
        UserProfile.objects.get_or_create(user=user)
        return user

    @staticmethod
    def _unique_username(base: str) -> str:
        if not base:
            import uuid
            return f'user_{uuid.uuid4().hex[:8]}'
        base = base.split('@')[0][:30]
        candidate = base
        i = 1
        while User.objects.filter(username=candidate).exists():
            candidate = f'{base}{i}'
            i += 1
        return candidate
