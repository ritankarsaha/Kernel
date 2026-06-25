from django.core.management.base import BaseCommand
from syllabus.models import SyllabusPhase, SyllabusWeek, SyllabusSession

SYLLABUS = [
    {
        'number': 0, 'name': 'Foundations',
        'theme': 'Open source basics, Git, GitHub, first PRs, dev tooling, reading codebases, communication',
        'start_week': 1, 'end_week': 8,
        'start_date': '2026-06-05', 'end_date': '2026-07-30',
        'weeks': [
            {
                'number': 1, 'title': 'Orientation & Open Source Philosophy',
                'date_start': '2026-06-05', 'date_end': '2026-06-11',
                'sessions': [
                    ('theory', 'What is open source?', '- License types — MIT, GPL, Apache — and why they matter\n- History of OSS: from GNU to Linux to modern tech giants\n- The economics of open source — how projects stay alive'),
                    ('live_coding', 'Dev environment setup', '- Install Git, configure SSH keys, and connect to GitHub\n- VS Code: GitLens, Prettier, and GitHub Copilot setup\n- Terminal basics: navigation, .bashrc / .zshrc, shell aliases'),
                    ('tips_tricks', 'The open source mindset', '- Ship early, iterate often — why done beats perfect in OSS\n- Search issues and PRs before asking: the research-first rule\n- Imposter syndrome in open source and how to push through it'),
                ],
            },
            {
                'number': 2, 'title': 'Git Fundamentals',
                'date_start': '2026-06-12', 'date_end': '2026-06-18',
                'sessions': [
                    ('theory', 'Git core concepts', '- Commits, branches, remotes — the mental model explained\n- HEAD, staging area, and the working tree in detail\n- How git history shapes collaboration in a real team'),
                    ('live_coding', 'Full Git workflow live', '- Clone, branch, commit, push — end to end on a real repo\n- Undo mistakes: reset, revert, stash — which to use when\n- Pull from upstream and resolve a simple merge conflict'),
                    ('pr_workshop', 'Your very first pull request', '- Fork a repo, push your branch, open a PR on GitHub\n- Write a clear PR title and description from day one\n- Read and respond to reviewer comments professionally'),
                ],
            },
            {
                'number': 3, 'title': 'GitHub Deep Dive',
                'date_start': '2026-06-19', 'date_end': '2026-06-25',
                'sessions': [
                    ('theory', 'The GitHub ecosystem', '- Issues, PRs, forks, stars, watches — a full platform tour\n- GitHub Actions overview — why CI runs on every PR\n- Labels, milestones, and project boards in real OSS projects'),
                    ('live_coding', 'Full contribution cycle live', '- Find a good-first-issue, fork, fix, PR — complete end-to-end\n- Write commit messages maintainers love: the 50/72 rule\n- Navigate a real CONTRIBUTING.md and follow it step by step'),
                    ('tips_tricks', 'GitHub power user tips', '- Keyboard shortcuts, filters, and search operators on GitHub\n- Configure notifications: stay informed without losing your mind\n- GitHub CLI (gh): create PRs and manage issues from terminal'),
                ],
            },
            {
                'number': 4, 'title': 'First Real Contribution',
                'date_start': '2026-06-26', 'date_end': '2026-07-02',
                'sessions': [
                    ('theory', 'Finding beginner-friendly issues', '- Label filters: good-first-issue, help-wanted, bug, documentation\n- Activity signals that indicate a welcoming project\n- Red flags: stale repos, no PR responses, mounting closed issues'),
                    ('live_coding', 'Live contribution session', '- Browse 5 real repos together, pick an issue, reproduce it\n- Fix a real bug live as a group — draft the PR description\n- Present the PR to the cohort for live critique and improvement'),
                    ('assignment', 'First contribution assignment', '- Submit at least 1 PR to any public open source repository\n- Document: what you found, what you fixed, and what you learned\n- Share your PR link in the cohort channel for peer review'),
                ],
            },
            {
                'number': 5, 'title': 'Dev Environments & Tooling',
                'date_start': '2026-07-03', 'date_end': '2026-07-09',
                'sessions': [
                    ('theory', 'Dev environment best practices', '- Virtual envs for Python, nvm for Node, rbenv for Ruby\n- Docker basics — why containerizing your dev environment matters\n- Environment variables, .env files, and secrets management'),
                    ('live_coding', 'Run a real OSS project locally', '- Clone a medium-sized OSS project and fully set it up\n- Debug setup failures: missing deps, port conflicts, env vars\n- Make a local change and run the test suite to verify'),
                    ('tips_tricks', 'Productivity tools for contributors', '- tmux / Zellij: multiple terminal panes and session persistence\n- fzf, ripgrep, and bat — the modern CLI productivity stack\n- Dotfiles and symlinks: carry your setup across every machine'),
                ],
            },
            {
                'number': 6, 'title': 'Reading Codebases',
                'date_start': '2026-07-10', 'date_end': '2026-07-16',
                'sessions': [
                    ('theory', 'Navigating large codebases', '- Entry points: main(), index.js, app.py — where to start reading\n- Architecture patterns: MVC, microservices, monorepo layouts\n- Use LSP and ctags to jump through a codebase efficiently'),
                    ('live_coding', 'Codebase treasure hunt', '- Trace from a bug report to the root cause — live walkthrough\n- Use test files to understand exactly what a function must do\n- Map the call stack of a feature end to end using a debugger'),
                    ('assignment', 'Architecture mapping lab', '- Draw the architecture of your target org\'s main repository\n- Identify 3 modules you could realistically contribute to\n- Write a 200-word codebase orientation for a hypothetical new dev'),
                ],
            },
            {
                'number': 7, 'title': 'Communication in Open Source',
                'date_start': '2026-07-17', 'date_end': '2026-07-23',
                'sessions': [
                    ('mentor_comms', 'Writing good issue comments', '- Tone, clarity, context — the three golden rules of OSS comms\n- Reproduce bugs before commenting: expected vs actual format\n- Never "fix ASAP" — how to communicate urgency respectfully'),
                    ('live_coding', 'Issue writing lab', '- Write 2 real issues on real projects live as a group\n- Title formats: [Bug], [Feature], [Docs] — when to use each\n- Add screenshots, stack traces, and environment info correctly'),
                    ('tips_tricks', 'Open source etiquette', '- "This is easy" and "why isn\'t this fixed" — phrases to avoid\n- Responding to rejection: a closed PR is never a personal failure\n- Review others\' PRs before submitting your own — build goodwill'),
                ],
            },
            {
                'number': 8, 'title': 'Phase 0 Review & PR Showcase',
                'date_start': '2026-07-24', 'date_end': '2026-07-30',
                'sessions': [
                    ('pr_workshop', 'Peer PR review session', '- Each student brings their best PR for full cohort review\n- How to write constructive code review feedback in writing\n- GitHub review tools: line comments, suggestions, approve/request'),
                    ('theory', 'Q&A and common mistakes recap', '- Top 5 mistakes new contributors make — a group retrospective\n- Open discussion: what clicked, what\'s still confusing from weeks 1–7\n- Preview of Phase 1: advanced skills and program deep dives'),
                    ('assignment', 'Phase 0 graduation checklist', '- Requirements: 3+ PRs submitted, 1 issue filed, 1 PR reviewed\n- Self-assessment: rate yourself 1–5 on each Phase 0 skill area\n- Set 3 personal SMART goals for Phase 1'),
                ],
            },
        ],
    },
    {
        'number': 1, 'name': 'Skill Building',
        'theme': 'Advanced Git, clean code, testing, docs, deep dives into all 5 programs, org selection',
        'start_week': 9, 'end_week': 16,
        'start_date': '2026-07-31', 'end_date': '2026-09-24',
        'weeks': [
            {
                'number': 9, 'title': 'Advanced Git Mastery',
                'date_start': '2026-07-31', 'date_end': '2026-08-06',
                'sessions': [
                    ('theory', 'Rebase, squash & cherry-pick', '- Interactive rebase: squash, reorder, and reword commits cleanly\n- Cherry-pick: applying a single commit across different branches\n- Merge vs rebase — when to use each and the trade-offs'),
                    ('live_coding', 'Conflict resolution live', '- Create a real merge conflict and resolve it step by step\n- Rebase a feature branch on top of updated main — fully live\n- Conflict markers explained: ours, theirs, and how to resolve'),
                    ('tips_tricks', 'Git power commands', '- git log --oneline --graph: visualizing branch history\n- git bisect: binary search to find the breaking commit fast\n- git stash, git worktree, and git reflog — lifesaver commands'),
                ],
            },
            {
                'number': 10, 'title': 'Writing Good Code',
                'date_start': '2026-08-07', 'date_end': '2026-08-13',
                'sessions': [
                    ('theory', 'Clean code principles', '- Naming: variables, functions, and files that explain themselves\n- Single responsibility: why small functions make great OSS PRs\n- Comments that add insight vs comments that restate the code'),
                    ('live_coding', 'Live code refactor session', '- Take a messy 200-line file and refactor it from scratch live\n- Extract functions, rename variables, remove dead code — live diff\n- Review your own changes before committing: the author review habit'),
                    ('pr_workshop', 'Code review masterclass', '- Give code review that improves quality without discouraging the author\n- Nit / suggestion / blocker — use review levels consistently\n- Receive reviews: respond, push back politely, and learn fast'),
                ],
            },
            {
                'number': 11, 'title': 'Testing for Contributors',
                'date_start': '2026-08-14', 'date_end': '2026-08-20',
                'sessions': [
                    ('theory', 'Why tests matter in open source', '- CI/CD pipelines — why your PR must pass all checks to merge\n- Unit vs integration vs e2e tests — what each layer protects\n- Read a failing test to understand what a function must do'),
                    ('live_coding', 'Add tests to a real project', '- Write unit tests for an existing function in a real OSS repo\n- Run the test suite locally: interpret pass, fail, and skip output\n- Add a regression test for a bug you found this week'),
                    ('assignment', 'Test-first (TDD) lab', '- Find an OSS issue, write the failing test first (TDD)\n- Then fix the bug so the test passes — the classic TDD cycle\n- Submit the PR with tests included — maintainers love this pattern'),
                ],
            },
            {
                'number': 12, 'title': 'Documentation Mastery',
                'date_start': '2026-08-21', 'date_end': '2026-08-27',
                'sessions': [
                    ('theory', 'Great documentation anatomy', '- README: the 7 sections every great README must include\n- CONTRIBUTING.md: the welcome mat for every new contributor\n- API docs: JSDoc, docstrings, Swagger — the right tool for your stack'),
                    ('live_coding', 'Improve real docs live', '- Find a project with poor docs — rewrite the README live together\n- Add a missing CONTRIBUTING.md to a real project as a group\n- Write a docstring for an undocumented function in a live codebase'),
                    ('assignment', 'CONTRIBUTING.md lab', '- Write a full CONTRIBUTING.md for a project you\'ve contributed to\n- Include: setup instructions, PR process, coding standards, testing\n- Share with the cohort for feedback before submitting as a PR'),
                ],
            },
            {
                'number': 13, 'title': 'GSoC Deep Dive',
                'date_start': '2026-08-28', 'date_end': '2026-09-03',
                'sessions': [
                    ('theory', 'GSoC complete program overview', '- Timeline: org apps, student apps, coding period, evals, results\n- Stipend structure: $1500–$3300 based on country purchasing power\n- What makes a competitive student application — org perspective'),
                    ('live_coding', 'GSoC org browser live session', '- Navigate summerofcode.withgoogle.com — filters, tags, org profiles\n- Filter by tech stack, project size, and beginner-friendliness\n- Build a shortlist of 5 orgs using GitHub activity and issue health'),
                    ('guest_talk', 'GSoC alumni guest talk', '- Past selected student shares how they found their org and idea\n- The proposal that got accepted — a full line-by-line walkthrough\n- Advice: what to do now (Sep) vs what to do in Feb before apps'),
                ],
            },
            {
                'number': 14, 'title': 'LFX Mentorship Deep Dive',
                'date_start': '2026-09-04', 'date_end': '2026-09-10',
                'sessions': [
                    ('theory', 'LFX Mentorship overview', '- LFX vs GSoC: CNCF, Linux Foundation, and cloud-native focus\n- Three terms: Spring, Summer, Fall — LFX Spring opens January\n- Stipend, certifications, and post-program job network value'),
                    ('live_coding', 'LFX portal walkthrough', '- Navigate mentorship.lfx.linuxfoundation.org live together\n- Filter projects by mentee skill level, tech stack, and term\n- Submit an interest form for 2 projects as a dry-run exercise'),
                    ('assignment', 'LFX research lab', '- Shortlist 3 LFX projects you would realistically apply to\n- Note: tech stack, prerequisites, and backgrounds of past mentees\n- Make at least 1 contribution to a target LFX project this week'),
                ],
            },
            {
                'number': 15, 'title': 'C4GT, ESOC & SOB Overview',
                'date_start': '2026-09-11', 'date_end': '2026-09-17',
                'sessions': [
                    ('theory', 'C4GT & ESOC deep dive', '- C4GT: Indian govt digital public goods — DPG products and scope\n- C4GT timeline: Feb applications, especially strong for Indian students\n- ESOC (European Summer of Code): open source contributions across European tech orgs'),
                    ('theory', 'SOB (Summer of Bitcoin) overview', '- SOB: Bitcoin and open source Bitcoin/Lightning ecosystem contributions\n- Application: proposal, code sample, and motivation letter\n- Advantage: lower competition than GSoC with comparable rewards'),
                    ('live_coding', 'Program priority ranking workshop', '- Map all 5 programs on effort vs impact for your specific profile\n- Rank programs by your tech stack, nationality, and career goals\n- Build a master calendar: all 5 programs\' deadlines in one view'),
                ],
            },
            {
                'number': 16, 'title': 'Finding Your Organization',
                'date_start': '2026-09-18', 'date_end': '2026-09-24',
                'sessions': [
                    ('theory', 'Org selection strategy', '- Criteria: community health, codebase size, mentor responsiveness\n- CHAOSS metrics: how to assess open source project health data\n- Red flags: stale issues, no PR responses, inactive maintainers'),
                    ('live_coding', 'Shortlisting workshop', '- Live GitHub search: filter by stars, last commit, contributor count\n- Check each org: any good-first-issue added in the past 30 days?\n- Test responsiveness: email the mentor list before committing'),
                    ('assignment', 'Top 3 organizations committed', '- Final deliverable: ranked list of your top 3 target organizations\n- For each: your planned contribution area and first issue to tackle\n- Share your list with your accountability partner for mutual review'),
                ],
            },
        ],
    },
    {
        'number': 2, 'name': 'Pre-Proposal',
        'theme': 'Deep contributions, org research, mentor communication, proposal writing',
        'start_week': 17, 'end_week': 24,
        'start_date': '2026-09-25', 'end_date': '2026-11-19',
        'weeks': [
            {
                'number': 17, 'title': 'Deep Dive into Target Orgs',
                'date_start': '2026-09-25', 'date_end': '2026-10-01',
                'sessions': [
                    ('theory', 'Accepted proposal analysis', '- Find past proposals: GSoC archive and org GitHub wikis/blogs\n- Dissect 3 accepted proposals: structure, tone, technical depth\n- What accepted proposals share in common — the pattern analysis'),
                    ('live_coding', 'Org codebase deep dive', '- Set up and fully run your target org\'s project locally\n- Map the data flow in the exact feature area you plan to propose\n- Identify 2 bugs or improvements in your proposed topic area'),
                    ('sprint', 'First targeted contribution sprint', '- 3-hour sprint: fix an issue in your exact proposal topic area\n- Goal: demonstrate technical understanding to the mentor via code\n- Push and open a PR — even a draft — by the end of sprint'),
                ],
            },
            {
                'number': 18, 'title': 'Mentor Communication Masterclass',
                'date_start': '2026-10-02', 'date_end': '2026-10-08',
                'sessions': [
                    ('mentor_comms', 'Writing the first email to a mentor', '- Subject formula: brief, professional, mention your contribution\n- Body: who you are, what you\'ve contributed, 1 specific question\n- The unwritten rule: always contribute before emailing a mentor'),
                    ('live_coding', 'First contact email role-play', '- Draft a real first-contact email to your target org\'s mentor live\n- Peer-review each other\'s emails for tone, clarity, and specificity\n- Send the actual email during class — real accountability moment'),
                    ('mentor_comms', 'Ongoing mentor communication rhythm', '- Weekly update emails: short, progress-focused, one ask maximum\n- How to ask a technical question without wasting mentor time\n- Handling no-response: polite follow-up after 5 business days'),
                ],
            },
            {
                'number': 19, 'title': 'Substantial Contributions',
                'date_start': '2026-10-09', 'date_end': '2026-10-15',
                'sessions': [
                    ('theory', 'What counts as "substantial"', '- Quality over quantity: 1 hard PR beats 5 documentation typo fixes\n- The contribution audit: how to honestly assess your PR portfolio\n- What maintainers notice: initiative, code quality, communication'),
                    ('live_coding', 'Live feature build session', '- Implement a real feature in your target org\'s codebase live\n- Write tests, update docs, craft a full PR description — full cycle\n- Present your PR to the cohort for live critique and refinement'),
                    ('sprint', '3-PR sprint week', '- Submit 3 meaningful PRs to your target org this week\n- At least 1 PR must be in your proposed project topic area\n- Update your contribution tracker spreadsheet by end of Friday'),
                ],
            },
            {
                'number': 20, 'title': 'Proposal Writing Part 1',
                'date_start': '2026-10-16', 'date_end': '2026-10-22',
                'sessions': [
                    ('proposal_review', 'Anatomy of a winning proposal', '- The 7 sections every GSoC proposal needs — with real examples\n- Your abstract: the most important 3 sentences in the document\n- Timeline section: weekly milestones, buffer weeks, eval checkpoints'),
                    ('live_coding', 'Proposal outline workshop', '- Build your complete proposal skeleton in a shared doc live\n- Write your 3-sentence abstract and present it to the cohort\n- Define your project\'s 3 deliverables with clear acceptance criteria'),
                    ('assignment', 'First 500 words assignment', '- Write the "About Me" and "Project Synopsis" sections this week\n- Link to all relevant contributions inside the proposal body\n- Submit to your accountability partner for a first read-through'),
                ],
            },
            {
                'number': 21, 'title': 'Proposal Writing Part 2',
                'date_start': '2026-10-23', 'date_end': '2026-10-29',
                'sessions': [
                    ('theory', 'The "why you" section', '- Your OSS story: a journey arc, not a bullet-point resume listing\n- What mentors are really asking: "Can this person ship software?"\n- Use your contributions as evidence — link every claim to a PR'),
                    ('live_coding', 'Technical deep dive section', '- Write the implementation plan: architecture, data flow, algorithms\n- Timeline breakdown: monthly phases → weekly tasks → verification\n- Anticipate reviewers: add a "risks and mitigations" section'),
                    ('pr_workshop', 'Peer review round 1', '- Exchange proposals with a partner for a complete read-through\n- Feedback template: clarity, technical credibility, timeline realism\n- Score each proposal 1–5 on the official GSoC selection rubric'),
                ],
            },
            {
                'number': 22, 'title': 'Mock Proposal Reviews',
                'date_start': '2026-10-30', 'date_end': '2026-11-05',
                'sessions': [
                    ('theory', 'The reviewer\'s perspective', '- How orgs shortlist: contributions first, proposal quality second\n- Common rejections: vague timelines, no technical depth, no PRs\n- How mentors choose between 2 strong proposals for the same slot'),
                    ('proposal_review', 'Full mock review panel', '- 3 students present; cohort plays org mentors and reviewers\n- Mentors ask: "Walk me through this specific design choice"\n- Every presenter gets structured written feedback from 5 peers'),
                    ('mentor_comms', 'Send draft to your real mentor', '- Share your proposal draft with your target org\'s mentor this week\n- Ask 1 focused question about your technical architecture or timeline\n- Track: did they respond? How did you update the proposal as a result?'),
                ],
            },
            {
                'number': 23, 'title': 'Advanced PR Skills',
                'date_start': '2026-11-06', 'date_end': '2026-11-12',
                'sessions': [
                    ('theory', 'Large PR strategies', '- When to split a PR: the 400-line heuristic and its exceptions\n- Stacked PRs: how to build a clean chain of dependent changes\n- Draft PRs: get early feedback before investing in full implementation'),
                    ('live_coding', 'Multi-commit masterclass', '- Atomic commits: each commit does exactly one logical thing — live\n- Rebase workflow: clean up a messy commit history before review\n- Co-authored-by: how to properly credit collaborators on a PR'),
                    ('tips_tricks', 'GitHub power features for contributors', '- PR templates: set them up and what each section should contain\n- Auto-linking: "Fixes #123" closes the issue when the PR merges\n- AI-assisted pre-review: catch common issues before human review'),
                ],
            },
            {
                'number': 24, 'title': 'Building Your Public Profile',
                'date_start': '2026-11-13', 'date_end': '2026-11-19',
                'sessions': [
                    ('theory', 'Your developer identity online', '- GitHub profile README: the 5 sections that actually matter\n- LinkedIn for open source: present your contributions professionally\n- Why blogging about your OSS journey compounds over time'),
                    ('live_coding', 'GitHub profile makeover live', '- Rewrite everyone\'s GitHub bio and pinned repos in class\n- Create a profile README with stats, skills, goals, and programs\n- Add program participation and OSS contributions to LinkedIn'),
                    ('assignment', 'Publish your first OSS blog post', '- Write 500 words about your open source journey so far\n- Publish on Dev.to or Hashnode — a real live post, not a draft\n- Share in the cohort and in your target org\'s community'),
                ],
            },
        ],
    },
    {
        'number': 3, 'name': 'Proposal Season',
        'theme': 'Technical specs, C4GT/SOB/ESOC applications, year-end sprint, LFX Spring',
        'start_week': 25, 'end_week': 32,
        'start_date': '2026-11-20', 'end_date': '2027-01-14',
        'weeks': [
            {
                'number': 25, 'title': 'Technical Proposal Deep Dive',
                'date_start': '2026-11-20', 'date_end': '2026-11-26',
                'sessions': [
                    ('theory', 'Writing technical specifications', '- Pseudocode in proposals: write it out, never just describe it vaguely\n- Architecture diagrams: draw your system design inside the PDF\n- Milestone granularity: monthly → weekly → daily deliverables'),
                    ('live_coding', 'Timeline estimation workshop', '- Split your project: pre-midterm, midterm, and post-midterm phases\n- Add 20% buffer to every estimate — OSS complexity surprises everyone\n- Map your timeline against known blockers: exams, travel, holidays'),
                    ('pr_workshop', 'Peer review round 2 — technical focus', '- Does the technical plan match the project\'s stated goals?\n- Are deliverables concrete and measurable, or vague and fluffy?\n- Would a maintainer trust this person to ship this project?'),
                ],
            },
            {
                'number': 26, 'title': 'C4GT Applications',
                'date_start': '2026-11-27', 'date_end': '2026-12-03',
                'sessions': [
                    ('theory', 'C4GT application format', '- C4GT targets Digital Public Goods (DPGs) — know what DPGs are\n- Application: contributions, statement of interest, technical fit\n- Timeline: applications in February, results announced in April'),
                    ('live_coding', 'C4GT portal walkthrough', '- Navigate c4gt.samagragovernance.in live — learn the filter system\n- Map each project\'s tech stack honestly against your skill set\n- Submit a statement of interest draft for your top C4GT project'),
                    ('assignment', 'C4GT draft submission lab', '- Complete your C4GT draft application in a shared doc this week\n- Include 2 contribution links to your target C4GT project\n- Peer-review each other\'s C4GT statements of interest'),
                ],
            },
            {
                'number': 27, 'title': 'SOB & ESOC Applications',
                'date_start': '2026-12-04', 'date_end': '2026-12-10',
                'sessions': [
                    ('theory', 'SOB (Summer of Bitcoin) strategy', '- SOB: Summer of Bitcoin — contribute to Bitcoin and Lightning open source projects\n- Application: proposal, code sample, and motivation letter\n- Lower competition than GSoC with comparable stipend levels'),
                    ('theory', 'ESOC (European Summer of Code) deep dive', '- ESOC: European Summer of Code — contribute to open source across European tech orgs\n- Applications typically Jan–Mar, summer coding period follows\n- File 1 PR to an ESOC-hosted repository before applying'),
                    ('assignment', 'SOB & ESOC draft submissions', '- Draft your SOB motivation letter this week (300 words minimum)\n- File 1 PR to an ESOC-hosted repository before the deadline\n- Build a master tracker: all 5 programs, all deadlines, all statuses'),
                ],
            },
            {
                'number': 28, 'title': 'End-of-Year Contribution Sprint',
                'date_start': '2026-12-11', 'date_end': '2026-12-17',
                'sessions': [
                    ('sprint', 'Year-end 4-hour contribution sprint', '- Max PRs merged before the December holiday maintenance freeze\n- Focus on your primary target org — build velocity before the slowdown\n- Document everything: PR links, review status, and reviewer feedback'),
                    ('proposal_review', 'Full cohort proposal review session', '- Every student presents their proposal status to the full cohort\n- Identify the top 3 gaps in each proposal — commit to fixing them\n- Quality bar: would a complete stranger understand your project idea?'),
                    ('mentor_comms', 'End-of-year mentor check-in', '- Send a brief end-of-year update email to your mentor this week\n- Report: contributions made, proposal progress, new-year questions\n- Ask: any project changes or new project ideas based on their feedback?'),
                ],
            },
            {
                'number': 29, 'title': 'Holiday Week — Async Learning',
                'date_start': '2026-12-18', 'date_end': '2026-12-24',
                'sessions': [
                    ('theory', 'Holiday reading & watching list', '- Read "Producing Open Source Software" by Karl Fogel (free online)\n- Watch recorded GSoC/LFX talks from past Google I/O and KubeCon\n- Study the architecture docs of your target project more deeply'),
                    ('proposal_review', 'Async peer proposal reviews', '- Leave detailed comments on 2 peers\' proposals asynchronously\n- Use the structured rubric developed in Week 22 for scoring\n- Document your own proposal improvements based on received feedback'),
                    ('assignment', 'Holiday contribution (1 PR minimum)', '- Maintainers are often MORE responsive during holidays — use this\n- Submit 1 PR to your target org even if it\'s a small docs fix\n- Prepare a year-end contribution summary for your January review'),
                ],
            },
            {
                'number': 30, 'title': 'New Year Planning',
                'date_start': '2026-12-25', 'date_end': '2026-12-31',
                'sessions': [
                    ('theory', '2027 program deadline master calendar', '- GSoC: org list ~Feb, student apps ~Mar, results ~May 2027\n- LFX Spring: apps Jan–Feb, coding Mar–May, results in March\n- C4GT Feb, ESOC Jan–Mar, SOB Feb–Mar — one master calendar'),
                    ('live_coding', 'SMART goals workshop for 2027', '- SMART goals: Specific, Measurable, Achievable, Relevant, Time-bound\n- Define your #1 goal: the exact program and org you\'re targeting\n- Set weekly contribution targets for January, February, and March'),
                    ('assignment', 'New year reflection prompts', '- Write: what worked in phases 0–3, what didn\'t, and what to change\n- Honest assessment: is your proposal technically strong enough yet?\n- Commitment letter: write to your future self — what will you do?'),
                ],
            },
            {
                'number': 31, 'title': 'New Year Sprint',
                'date_start': '2027-01-01', 'date_end': '2027-01-07',
                'sessions': [
                    ('sprint', '2027 kick-off contribution sprint', '- First PR of 2027 in the first 48 hours — set the tone for the year\n- Sprint goal: 3 PRs to your primary org in the first week\n- Share your kick-off PR in the cohort chat as public accountability'),
                    ('theory', 'LFX Spring opens — full breakdown', '- LFX Spring applications open mid-to-late January — be ready\n- Review the updated LFX Spring project list — new projects each term\n- Check if any LFX projects overlap with your GSoC target org'),
                    ('proposal_review', 'GSoC draft v1 cohort review', '- Share your GSoC proposal draft v1 with the full cohort today\n- Score every proposal on the official rubric (1–5 per category)\n- Focus: is the technical credibility believable? Is the timeline real?'),
                ],
            },
            {
                'number': 32, 'title': 'LFX Spring Applications',
                'date_start': '2027-01-08', 'date_end': '2027-01-14',
                'sessions': [
                    ('theory', 'LFX Spring deep dive', '- Spring term: coding Mar 1–May 31 — runs parallel to GSoC apps\n- $3,000 stipend for LFX Spring mentees (verify current amounts)\n- Applying to LFX is fully compatible with GSoC — do both if eligible'),
                    ('live_coding', 'LFX submission walkthrough', '- Navigate the LFX portal live and submit a real application\n- Upload resume, contribution links, and cover letter in the portal\n- Review: what a strong LFX application looks like vs a weak one'),
                    ('mentor_comms', 'LFX mentor outreach strategy', '- LFX mentors are listed on the project page — email them directly\n- Template: "I applied for LFX project X — here are contributions Y, Z"\n- Follow up after 7 days with no response — persistence is respected'),
                ],
            },
        ],
    },
    {
        'number': 4, 'name': 'Application Rush',
        'theme': 'GSoC org announcement, proposal drafts, submission, post-submission strategy, results',
        'start_week': 33, 'end_week': 44,
        'start_date': '2027-01-15', 'end_date': '2027-04-08',
        'weeks': [
            {
                'number': 33, 'title': 'GSoC Org Announcement Prep',
                'date_start': '2027-01-15', 'date_end': '2027-01-21',
                'sessions': [
                    ('theory', 'Pre-announcement strategy', '- GSoC org list drops late January or early February — be ready\n- Prepare now: contribute to your most likely orgs before the list\n- Backup list: 5 orgs you\'d apply to if your primary isn\'t accepted'),
                    ('sprint', 'Contribution intensity sprint', '- Double your contribution velocity this week — intensity matters now\n- Focus exclusively on your primary and backup orgs in this sprint\n- Goal: 5+ high-quality PR links ready to paste into your application'),
                    ('proposal_review', 'GSoC proposal draft v2 review', '- Share proposal draft v2 with your accountability partner today\n- Key upgrade: stronger technical plan and tighter timeline milestones\n- Send to your mentor for final pre-announcement feedback this week'),
                ],
            },
            {
                'number': 34, 'title': 'Intensive Contribution Week',
                'date_start': '2027-01-22', 'date_end': '2027-01-28',
                'sessions': [
                    ('sprint', '2 PRs minimum — no exceptions', '- 2 high-quality PRs merged or in review by Friday — minimum bar\n- At least 1 PR must be in your proposed project\'s specific code area\n- No trivial fixes: documentation-only PRs don\'t count as "substantial"'),
                    ('pr_workshop', 'Code review blitz', '- Review 5 open PRs in your target org this week\n- Leave detailed, constructive comments — maintainers notice great reviewers\n- Being a quality reviewer often impresses mentors more than PRs alone'),
                    ('sprint', 'Bug hunt sprint', '- Spend 2 hours actively reproducing open bugs in your target org\n- File well-formatted bug reports for every bug you can reproduce\n- Fix 1 of the bugs you find and submit it as a PR this week'),
                ],
            },
            {
                'number': 35, 'title': 'GSoC Org List Announced',
                'date_start': '2027-01-29', 'date_end': '2027-02-04',
                'sessions': [
                    ('live_coding', 'Org list watch party + analysis', '- Real-time cohort session: is your primary org on the list?\n- If yes: map their listed project ideas against your proposal draft\n- If no: activate your backup plan immediately — pivot, don\'t panic'),
                    ('live_coding', 'Post-announcement outreach blitz', '- Email your target org\'s mentor within 24 hours of announcement\n- Template: "I contributed X, Y, Z — I plan to propose project P"\n- Join the org\'s Slack / IRC / mailing list right now if not yet done'),
                    ('tips_tricks', 'Parallel application management tips', '- Running 2–3 program applications simultaneously without burnout\n- Master tracker: all programs, all deadlines, all contacts — one sheet\n- Why multiple applications reduce anxiety instead of increasing it'),
                ],
            },
            {
                'number': 36, 'title': 'GSoC Proposal Draft 1',
                'date_start': '2027-02-05', 'date_end': '2027-02-11',
                'sessions': [
                    ('sprint', '3-hour proposal writing sprint', '- Dedicated block: write or fully rewrite your proposal draft today\n- Goal: a complete, structured proposal by end of this sprint session\n- No distractions — write, code, cite, and nothing else for 3 hours'),
                    ('proposal_review', 'Group proposal workshop', '- Every student presents draft 1 in 5 minutes to the full cohort\n- Feedback: what\'s missing, what\'s unclear, and what\'s genuinely strong\n- Each student identifies their #1 fix before sending to their mentor'),
                    ('mentor_comms', 'Send draft 1 to your org mentor', '- Cover email: "Here is draft 1 — feedback on timeline and tech section?"\n- Give the mentor 5 business days to respond before any follow-up\n- Begin implementing their feedback the moment you receive a reply'),
                ],
            },
            {
                'number': 37, 'title': 'GSoC Proposal Draft 2',
                'date_start': '2027-02-12', 'date_end': '2027-02-18',
                'sessions': [
                    ('proposal_review', 'Incorporate mentor feedback live', '- Work through mentor feedback note by note in a shared doc live\n- For each note: understand why they flagged it, then fix it properly\n- Generate 2 new technical questions to ask the mentor in your reply'),
                    ('live_coding', 'Mentor call simulation', '- A peer acts as your mentor — you present and defend the proposal\n- Hard questions: "Why this approach?", "What if module Y fails?"\n- Practice confident answers without over-explaining or being defensive'),
                    ('sprint', 'Contribution push — 2 more PRs', '- Application window is imminent — keep building contribution history\n- Submit 2 PRs to your org this week as you finalize the proposal\n- Ask mentor: "Any specific issue you\'d like me to fix before apps open?"'),
                ],
            },
            {
                'number': 38, 'title': 'GSoC Proposal Final Polish',
                'date_start': '2027-02-19', 'date_end': '2027-02-25',
                'sessions': [
                    ('theory', 'Proofreading techniques', '- Read your proposal aloud — awkward phrasing reveals itself immediately\n- Grammarly first, then a human peer review — both layers are essential\n- Cut all filler: replace every "I will try to" with "I will"'),
                    ('live_coding', 'GSoC portal submission dry run', '- Log into summerofcode.withgoogle.com — submit a test draft today\n- Master all form fields, character limits, and the PDF upload process\n- Screenshot your final draft — have it ready when the window opens'),
                    ('tips_tricks', 'Application week survival guide', '- Sleep and exercise during application week — mental clarity matters\n- Don\'t obsessively refresh after submitting — trust your preparation\n- Submit LFX and C4GT backup applications BEFORE the GSoC window opens'),
                ],
            },
            {
                'number': 39, 'title': 'GSoC Applications Open',
                'date_start': '2027-02-26', 'date_end': '2027-03-04',
                'sessions': [
                    ('sprint', 'Submit on day 1 of the window', '- Best practice: finalize and submit your proposal on the very first day\n- Post-submission edits are allowed — but don\'t rely on the window\n- Message your mentor: "Submitted — here is my proposal link"'),
                    ('assignment', 'Cohort accountability check-in', '- Roll call: who has submitted? Who is still working? What\'s blocking?\n- Accountability partners review each other\'s final submitted proposals\n- Address last-minute panics with structured cohort support, not solo anxiety'),
                    ('mentor_comms', 'Post-submission mentor email', '- Email: "I submitted — thank you for all of your guidance and feedback"\n- Attach or link your final submitted proposal in the email body\n- Ask: "Any final context I should add before the window closes?"'),
                ],
            },
            {
                'number': 40, 'title': 'Post-Submission Strategy',
                'date_start': '2027-03-05', 'date_end': '2027-03-11',
                'sessions': [
                    ('theory', 'The waiting period playbook', '- Keep contributing after submitting — orgs value ongoing engagement\n- Wait time: 6–8 weeks from submission close to results announcement\n- What to do: keep PRs flowing, sharpen skills, and help peers'),
                    ('theory', 'Backup application strategy', '- If you applied to LFX, follow up with your LFX mentor this week\n- C4GT applications are now open — finalize and submit if you haven\'t\n- SOB last call: verify if SOB applications are still accepting'),
                    ('theory', 'How orgs evaluate proposals', '- Stage 1: contribution check — quality of code you\'ve already merged\n- Stage 2: proposal quality — technical credibility and timeline realism\n- Stage 3: mentor preference — the mentor usually makes the final call'),
                ],
            },
            {
                'number': 41, 'title': 'Interview Preparation',
                'date_start': '2027-03-12', 'date_end': '2027-03-18',
                'sessions': [
                    ('mentor_comms', 'Mentor video call prep', '- Some orgs call shortlisted students — prepare a 2-minute pitch\n- Pitch formula: "I am X, I built Y, I plan to build Z because W"\n- Prepare 3 sharp technical questions for the mentor — shows depth'),
                    ('live_coding', '30-minute mock mentor call', '- A peer acts as your mentor — pitch and defend your proposal live\n- Hard question: "Walk me through your week 3 milestone verification"\n- Feedback after: pitch clarity, technical confidence, and engagement'),
                    ('assignment', 'Technical readiness checklist', '- Can you build a working prototype of your week 1 deliverable today?\n- Do you have all dependencies, repo access, and environment set up?\n- Identify any skill gaps now — 6 weeks to close them before coding starts'),
                ],
            },
            {
                'number': 42, 'title': 'Alumni AMA & Contribution Marathon',
                'date_start': '2027-03-19', 'date_end': '2027-03-25',
                'sessions': [
                    ('guest_talk', 'Alumni panel — open floor Q&A', '- 3–4 past GSoC, LFX, and C4GT alumni answer your questions live\n- Ask: what surprised you? What would you do differently? What helped?\n- Real talk from people who have done it — no filters, no PR spin'),
                    ('sprint', 'Contribution marathon week', '- Keep contributing — especially if your org released new issues\n- Aim for 3 PRs this week: sustained engagement after submission matters\n- Update your full contribution tracker with status of every open PR'),
                    ('theory', 'Managing the wait — mental health', '- Results anxiety is real — acknowledge it and plan for it concretely\n- Schedule completely non-OSS activities this week — your health matters\n- If you\'ve done your best: you have. Trust the preparation you built.'),
                ],
            },
            {
                'number': 43, 'title': 'Final Pre-Results Push',
                'date_start': '2027-03-26', 'date_end': '2027-04-01',
                'sessions': [
                    ('sprint', 'Feature PR sprint', '- Submit 1 feature PR (not just a bug fix) to your target org\n- A feature PR demonstrates you understand the product roadmap and vision\n- Even a small feature signals self-direction and initiative to mentors'),
                    ('proposal_review', 'Proposal retrospective', '- Re-read your submitted proposal — what would you change today?\n- Document proposal learnings for your next application cycle\n- Honest question: if you submitted it right now, would it get selected?'),
                    ('guest_talk', 'Handling rejection — alumni guest talk', '- Alumni share: "I didn\'t get selected the first time — here\'s what happened"\n- How the rejection led to better preparation and eventual selection\n- The long game: OSS reputation compounds — this is never the last chance'),
                ],
            },
            {
                'number': 44, 'title': 'GSoC Results Announcement',
                'date_start': '2027-04-02', 'date_end': '2027-04-08',
                'sessions': [
                    ('live_coding', 'Results watch party + analysis', '- Real-time cohort session: check results together for moral support\n- If selected: review acceptance email and bonding period requirements\n- If not selected: debrief immediately — what fell short? What\'s next?'),
                    ('theory', 'If selected: your next steps', '- Bonding period: community integration before coding — take it seriously\n- Set up all tools, channels, and weekly sync cadence with your mentor\n- Start a public coding journal: blog weekly about your program progress'),
                    ('theory', 'If not selected: the bounce-back plan', '- LFX Summer opens soon — apply immediately with your polished proposal\n- Email your org mentor: request specific feedback on your proposal quality\n- Commit to 3 months of contributing — apply again next year, stronger'),
                ],
            },
        ],
    },
    {
        'number': 5, 'name': 'Results & Launch',
        'theme': 'Acceptance, coding prep, advanced workflows, graduation',
        'start_week': 45, 'end_week': 48,
        'start_date': '2027-04-09', 'end_date': '2027-05-07',
        'weeks': [
            {
                'number': 45, 'title': 'Pre-Coding Period Prep',
                'date_start': '2027-04-09', 'date_end': '2027-04-15',
                'sessions': [
                    ('mentor_comms', 'First week with your mentor', '- Schedule your kickoff call: agenda, working hours, and comm channel\n- Share your onboarding doc: goals, context, prior contributions, questions\n- Establish a weekly sync cadence — most successful mentees meet weekly'),
                    ('live_coding', 'Full project dev environment setup', '- Set up the exact dev environment the project requires — no shortcuts\n- Run all tests and make a trivial change to verify the full cycle works\n- Create a local branch named after your first milestone to start work'),
                    ('theory', 'Community bonding strategy', '- Join every channel your org uses: Slack, Discord, IRC, mailing list\n- Introduce yourself: who you are, what you\'re building, your hours\n- Study how the community communicates — culture varies widely across orgs'),
                ],
            },
            {
                'number': 46, 'title': 'Advanced Workflows & Automation',
                'date_start': '2027-04-16', 'date_end': '2027-04-22',
                'sessions': [
                    ('theory', 'GitHub Actions deep dive', '- Understand every CI check running on your project\'s PRs\n- Set up act locally: test Actions workflows before pushing to CI\n- Write your first custom workflow: lint on push, full tests on PR'),
                    ('live_coding', 'Pro contributor toolkit', '- Code review tools: Reviewpad, CodeRabbit, manual checklists\n- PR templates: write them so contributors fill them correctly and fully\n- Semantic versioning and changelogs: what CONTRIBUTING.md doesn\'t cover'),
                    ('tips_tricks', 'Contributing at scale', '- Manage being a mentee while still reviewing and helping others\n- GitHub Projects and milestones: track your work like a product manager\n- Document your decisions: why you built it this way saves future-you'),
                ],
            },
            {
                'number': 47, 'title': 'Building Your Legacy',
                'date_start': '2027-04-23', 'date_end': '2027-04-29',
                'sessions': [
                    ('guest_talk', 'Alumni showcase presentations', '- Past GSoC and LFX students present the projects they built end to end\n- Q&A: what does a finished GSoC project actually look like at the end?\n- Lessons: what they wish they had done differently across the year'),
                    ('theory', 'Becoming a mentor', '- The pathway to becoming a GSoC or LFX mentor — shorter than you think\n- Contributing 1–2 more years after your program makes you mentor-ready\n- Why mentoring gives back more than it costs — the compounding OSS effect'),
                    ('live_coding', 'Cohort lightning talks', '- Every student gives a 5-minute talk on their open source journey\n- Format: 1 slide — what you contributed, what you learned, what\'s next\n- Recorded and published for the broader open source community'),
                ],
            },
            {
                'number': 48, 'title': 'Graduation & Celebration',
                'date_start': '2027-04-30', 'date_end': '2027-05-07',
                'sessions': [
                    ('live_coding', 'Final project showcase', '- Selected program students present their work-in-progress to the cohort\n- Students awaiting results present their best contribution of the year\n- Awards: top contributor, most improved, and best proposal of the cohort'),
                    ('tips_tricks', 'The road ahead', '- Career paths from OSS: full-time at the org, FAANG, consulting\n- Maintain your open source presence post-program: 1 PR per week minimum\n- The OSS community is small — every interaction today is a future reference'),
                    ('theory', 'Cohort wrap-up ceremony', '- Certificates of completion issued for all 48-week participants\n- Retrospective: what this cohort would change about the syllabus itself\n- Alumni network: stay connected and help guide next year\'s cohort'),
                ],
            },
        ],
    },
]


class Command(BaseCommand):
    help = 'Seed the 48-week OSS programs syllabus'

    def add_arguments(self, parser):
        parser.add_argument('--clear', action='store_true', help='Delete existing data before seeding')

    def handle(self, *args, **options):
        if options['clear']:
            SyllabusPhase.objects.all().delete()
            self.stdout.write('Cleared existing syllabus data.')

        for phase_data in SYLLABUS:
            phase, _ = SyllabusPhase.objects.update_or_create(
                number=phase_data['number'],
                defaults={
                    'name': phase_data['name'],
                    'theme': phase_data['theme'],
                    'start_week': phase_data['start_week'],
                    'end_week': phase_data['end_week'],
                    'start_date': phase_data['start_date'],
                    'end_date': phase_data['end_date'],
                },
            )

            for week_data in phase_data['weeks']:
                week, _ = SyllabusWeek.objects.update_or_create(
                    number=week_data['number'],
                    defaults={
                        'phase': phase,
                        'title': week_data['title'],
                        'date_start': week_data['date_start'],
                        'date_end': week_data['date_end'],
                    },
                )

                SyllabusSession.objects.filter(week=week).delete()
                for order, (session_type, title, content) in enumerate(week_data['sessions']):
                    SyllabusSession.objects.create(
                        week=week,
                        session_type=session_type,
                        title=title,
                        content_markdown=content,
                        order=order,
                    )

            self.stdout.write(f'  Phase {phase_data["number"]}: {phase_data["name"]} ({len(phase_data["weeks"])} weeks)')

        self.stdout.write(self.style.SUCCESS('Syllabus seeded: 6 phases, 48 weeks, 144 sessions.'))
