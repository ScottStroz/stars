# MySQL Stars

MySQL Stars celebrates people who share their knowledge of MySQL through
presentations, blog posts, videos, workshops, and other community activities.
This repository holds participant profiles and their public activity records.

[Browse the roster](roster/) or start with the
[Star profile template](star-profile-template.md).

## Repository layout

| Path | Purpose |
| --- | --- |
| `README.md` | Program repository and contribution instructions |
| `star-profile-template.md` | Copyable profile and activity template |
| `roster/.gitkeep` | Placeholder that keeps the roster directory in Git |
| `roster/<your-chosen-folder>/readme.md` | One Star's profile and all their activities |
| `.github/workflows/stars-avatar.yml` | Avatar automation workflow |
| `scripts/add_star_avatar.py` | Script used by the workflow |

Choose your own folder name under `roster`, such as `roster/scott-stroz/`.
It does not need to match your GitHub username. Each Star has one profile
README; add activities to that file instead of creating a file per activity.

## Create your profile

1. Sign in to the GitHub account whose avatar you want on your profile.
2. Fork this repository and create a branch for your profile.
3. Copy [star-profile-template.md](star-profile-template.md) to
   `roster/<your-chosen-folder>/readme.md`. Choose a folder name that is not
   already in use. Lowercase words separated by hyphens are convenient.
4. Replace the placeholders with your name, an introduction in **About me**,
   and an answer to **What is your favorite MySQL feature?**
5. Add your community activities using the repeatable block in the template.
   If you have none to report yet, remove the example activity block and keep
   the **Community activities** heading.
6. Commit your changes and open a pull request targeting this repository's
   `main` branch. Submit your own initial profile PR: the PR author identifies
   whose GitHub avatar to display.
7. A maintainer will review your submission and may request changes before
   merging it.

You can use GitHub's web editor or a local Git client. In the web editor, create
`roster/<your-chosen-folder>/readme.md` using **Add file > Create new file**, then
paste the template's raw Markdown. Keep your PR focused on your own profile.
Do not add or change another participant's profile without coordinating with
maintainers.

## Record your activities

Edit your existing `roster/<your-chosen-folder>/readme.md` and open another PR.
Copy the complete activity block, from its `###` title through its description,
for each activity. Put the newest activities first.

Use one of the following activity types exactly:

- Conference presentation
- User group presentation
- School presentation
- Blog post
- Video
- Workshop
- Community event
- Other

For each activity, include its title, type, date, event or platform, public
link, and a short description of your role and how it relates to MySQL.
Use dates in `YYYY-MM-DD` format. For blog posts and videos, use the publication
date. Record completed or published activities.

Use `Not applicable` when there is no event or platform. Use `Not available`
when there is no public evidence link, slide deck, or recording. Keep all field
labels in place, including those for unavailable links, and remove remaining
square-bracket placeholders before submitting.

## Your GitHub avatar

After your profile PR merges into `main`, an action reads that PR's author and
adds a linked GitHub avatar at the top of the profile README. The folder name
is not used to determine the account, and the person who clicks Merge does
not supply the avatar.

The action opens a separate **Add GitHub avatars to Star profiles** PR. A
maintainer must merge that follow-up PR before the image appears on `main`.
Your picture will not appear on `main` immediately after the initial profile
PR is merged.

The image is linked to your GitHub account by its numeric user ID; it is not
uploaded into this repository. A changed GitHub profile picture appears after
GitHub/browser caching refreshes. Later profile edits preserve the existing
avatar, even when submitted by a maintainer.

Leave the `mysql-stars-avatar:start` and `mysql-stars-avatar:end` comments and
the image between them intact. To correct a linked account, ask a maintainer
to review an explicit change to that block.

## Public information

Profiles, activity submissions, PR discussions, and Git history are public.
Share only information you intend to publish. Do not include private contact
details, attendee information, credentials, or confidential material. Links
should point to public content.

Contact the program maintainers through the program's established contact
channel if you need a correction or removal. Do not post additional private
information in a public issue or PR. Deleting a file does not erase earlier
Git history or copies held in forks and clones.

## Maintainer setup

1. Install `star-profile-template.md` and this `README.md` at the repository
   root. Put the workflow at `.github/workflows/stars-avatar.yml` and the Python
   script at `scripts/add_star_avatar.py`. The `scripts` folder stays at the
   repository root, outside `roster`. Include `roster/.gitkeep` so Git tracks
   the roster directory before the first profile is added. This placeholder
   can remain after profiles are added.
2. Keep only this avatar workflow enabled. If you installed the earlier
   `.github/workflows/star-avatars.yml` (without the `s` after `stars`), remove
   that older workflow. The older `scripts/update_star_avatars.py` script is
   no longer used by this version and can also be removed.
3. In **Settings > Actions > General > Workflow permissions**, enable
   **Allow GitHub Actions to create and approve pull requests** and save.
   Organization policy may require an administrator to enable this setting
   and allow `peter-evans/create-pull-request`. The workflow creates PRs; it
   does not approve or merge them.
4. Merge the workflow and script into `main` before accepting profile PRs.
5. Review and merge the generated avatar PRs. Reserve branches beginning with
   `automation/star-avatars` for this workflow; do not use them for participant
   submissions.

The workflow runs when a PR into `main` closes and is merged. Closing without
merging skips the job. It checks out trusted `main` and processes only changed
`roster/<folder>/readme.md` profiles; uppercase `README.md` is also accepted.
The root README, template, and other documentation are excluded.
It does not check out or execute code from an unmerged contributor branch.

Each original submission has its own avatar PR branch, so separate submissions
can have pending avatar changes at the same time. Re-running a failed job uses
the same branch for that submission. Existing valid avatar blocks are preserved;
malformed markers stop the script for correction. Python 3 and its standard
library are the script's only dependencies.

### Move existing profiles into the roster

Move each existing participant folder into `roster`, for example from
`scott-stroz/readme.md` to `roster/scott-stroz/readme.md`. Preserve existing avatar
blocks and update any links to the old paths. Relative links to files outside
the participant folder may also need updating because the folder is one level
deeper.

If a profile does not yet have an avatar, have that participant submit its move
or a later profile edit themselves, or add the correct avatar explicitly during
maintainer review. A maintainer-authored PR adding a missing avatar would
otherwise use the maintainer's account.

The workflow does not backfill profiles from past PRs automatically. For a
profile without an avatar, a new merged profile edit submitted by that Star
will trigger the addition. Existing avatar PRs targeting old paths should be
resolved before migration or closed and replaced after migration.

### Troubleshooting

- **Actions cannot create or approve pull requests:** enable the repository
  setting described above, then use **Re-run jobs > Re-run failed jobs**.
- **The run succeeded but no picture appears:** check for the separate avatar
  PR and merge it; then view the profile README on `main`.
- **No avatar change was proposed:** confirm the merged PR changed a profile
  at exactly `roster/<folder>/readme.md` and that the file has no existing
  avatar block. Folder names beginning with `.` are excluded.
- **Malformed avatar markers:** restore one complete matching start/end block
  or remove the damaged block and let the Star submit the corrective PR.

### Future content validation

This bundle adds avatar automation only. Automated checks for required profile
sections, activity fields, date and URL formats, unfilled placeholders, and
Markdown style have not yet been installed. Maintainers should check these
items during review.

Avatar PRs created with the default `GITHUB_TOKEN` do not trigger ordinary
`pull_request` or `push` workflows. When adding required content checks,
configure an approved GitHub App token or another supported validation route
for those PRs. Keep branch protection and required checks in place.
