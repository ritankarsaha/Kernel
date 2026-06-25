from django.core.management.base import BaseCommand
from crypto.models import CryptoCourse


COURSES = [
    {
        'name': 'bitcoin-learning',
        'display_name': 'Bitcoin Learning',
        'description': 'Master Bitcoin from first principles — UTXO model, scripting, Lightning, and beyond.',
        'order': 1,
    },
    {
        'name': 'bitcoin-open-source',
        'display_name': 'Bitcoin Open Source',
        'description': 'Contribute to Bitcoin Core and the broader Bitcoin open-source ecosystem.',
        'order': 2,
    },
    {
        'name': 'bitcoin-bots',
        'display_name': 'Bitcoin Bots',
        'description': 'Build automated trading and arbitrage bots on the Bitcoin network.',
        'order': 3,
    },
    {
        'name': 'liquid',
        'display_name': 'Liquid Network',
        'description': 'Build on the Liquid sidechain — fast settlements, confidential transactions, asset issuance.',
        'order': 4,
    },
    {
        'name': 'ethereum',
        'display_name': 'Ethereum',
        'description': 'Smart contracts, DeFi protocols, and dApp development on Ethereum.',
        'order': 5,
    },
    {
        'name': 'solana',
        'display_name': 'Solana',
        'description': 'High-performance program development on Solana using Rust and Anchor.',
        'order': 6,
    },
]


class Command(BaseCommand):
    help = 'Seed initial crypto courses'

    def handle(self, *args, **kwargs):
        created_count = 0
        for data in COURSES:
            _, created = CryptoCourse.objects.get_or_create(
                name=data['name'],
                defaults={
                    'display_name': data['display_name'],
                    'description': data['description'],
                    'price_inr': 50_000,
                    'order': data['order'],
                    'is_active': True,
                },
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"  created: {data['display_name']}"))
            else:
                self.stdout.write(f"  exists:  {data['display_name']}")

        self.stdout.write(self.style.SUCCESS(f'\nDone — {created_count} courses created.'))
