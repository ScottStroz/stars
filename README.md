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
