"""Add PR-author avatars to changed roster/<any-folder>/readme.md profiles."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

START = '<!-- mysql-stars-avatar:start -->'
END = '<!-- mysql-stars-avatar:end -->'


def add_avatar(content, username, user_id):
    if START in content or END in content:
        if content.count(START) != 1 or content.count(END) != 1:
            raise ValueError('Malformed avatar markers')
        if content.index(END) < content.index(START):
            raise ValueError('Malformed avatar markers')
        return content
    newline = '\r\n' if '\r\n' in content else '\n'
    block = newline.join([
        START,
        f'<img src="https://avatars.githubusercontent.com/u/{int(user_id)}?s=160" '
        f'alt="GitHub avatar" width="120" height="120">',
        END,
        '',
        '',
    ])
    return block + content


def main():
    event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
    pr = event['pull_request']
    repository = os.environ['GITHUB_REPOSITORY']
    api = os.environ.get('GITHUB_API_URL', 'https://api.github.com')
    files = []
    for page in range(1, 31):
        request = Request(
            f"{api}/repos/{repository}/pulls/{pr['number']}/files"
            f'?per_page=100&page={page}',
            headers={
                'Authorization': f"Bearer {os.environ['GH_TOKEN']}",
                'Accept': 'application/vnd.github+json',
                'X-GitHub-Api-Version': '2022-11-28',
            },
        )
        with urlopen(request, timeout=30) as response:
            batch = json.load(response)
        files.extend(batch)
        if len(batch) < 100:
            break
    else:
        raise RuntimeError('PR is too large to process automatically')

    updates = []
    for changed in files:
        if changed['status'] not in {'added', 'modified', 'renamed'}:
            continue
        path = Path(changed['filename'])
        if (len(path.parts) != 3 or path.parts[0] != 'roster'
                or path.parts[1].startswith('.')
                or path.name.lower() != 'readme.md' or '..' in path.parts):
            continue
        if (path.is_symlink() or path.parent.is_symlink()
                or Path('roster').is_symlink()):
            raise RuntimeError(f'Profile paths must not be symlinks: {path}')
        if not path.is_file():
            continue
        content = path.read_bytes().decode('utf-8')
        updated = add_avatar(content, pr['user']['login'], pr['user']['id'])
        if updated != content:
            updates.append((path, updated))
    for path, updated in updates:
        path.write_bytes(updated.encode('utf-8'))
        print(f'Added avatar to {path}')


if __name__ == '__main__':
    main()
