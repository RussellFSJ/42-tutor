# Installation check — 13 December 2026

Filesystem installation and devbox startup: **pass**. Agent runtime discovery and policy loading: **unverified**, with authentication unavailable in the disposable containers. No installer defect was found and `install.sh` was unchanged.

Tutor base revision: `7be2b3d52da7f3a9b7d9999fa68f0b7781204c5b`; checks used the working tree. Devbox revision: `8fbdfb6` (clean checkout). All checks ran from the Tutor project root in Linux containers using the installed Docker images and the sibling devbox Compose configuration.

The existing Codex and Claude images contained an older entrypoint (SHA-256 `66b8cc60b5813fe685846173535f03a19c3283611a0bed645cfccd7afbe3527f`). Rebuilding replaced it with the current checkout's entrypoint (SHA-256 `f47478ae1562cad3964a92465972218c2b2280b817f755f3ae91873173b36d92`). The rebuilt versions were Codex CLI `0.177.3` and Claude Code `2.1.332`. The local devbox configuration selected the Codex version.

Commands, run from the Tutor root:

```sh
docker compose -f ../42-devbox/docker-compose.yml build 42-codex 42-claude

docker compose -f ../42-devbox/docker-compose.yml run --rm -T \
  --workdir /workspace/42-tutor 42-dev python3 tests/check_installation.py \
  --devbox-entrypoint /workspace/42-devbox/agent-entrypoint.sh -v

docker compose -f ../42-devbox/docker-compose.yml run --rm -T \
  --workdir /workspace/42-tutor 42-dev sh -c 'sh -n install.sh && git diff --check'

# Executed once for each image:
docker run --rm --platform linux/amd64 \
  -v /Users/russ1337/workspace/42-tutor:/workspace/42-tutor:ro \
  -w /workspace/42-tutor 42-devbox:codex \
  python3 tests/check_installation.py \
  --devbox-entrypoint /usr/local/bin/agent-entrypoint.sh -v
docker run --rm --platform linux/amd64 \
  -v /Users/russ1337/workspace/42-tutor:/workspace/42-tutor:ro \
  -w /workspace/42-tutor 42-devbox:claude \
  python3 tests/check_installation.py \
  --devbox-entrypoint /usr/local/bin/agent-entrypoint.sh -v

docker run --rm --platform linux/amd64 --entrypoint sh 42-devbox:codex \
  -c 'sha256sum /usr/local/bin/agent-entrypoint.sh; codex --version; codex login status'
docker run --rm --platform linux/amd64 --entrypoint sh 42-devbox:claude \
  -c 'sha256sum /usr/local/bin/agent-entrypoint.sh; claude --version; claude auth status'
```

Build, shell syntax, and diff checks passed. The runner passed all five test methods against the current devbox script and both built images. Default startup in each rebuilt agent image linked all 12 student skills with zero conflicts. Test fixtures were disposable, outside the Tutor checkout, and included spaces in checkout and learner paths.

Coverage included Codex/Claude full and policy-only modes; exact installed policy, journey, progress and skill content; Claude policy import; repeated installs preserving learner notes and custom instructions; edited skill rejection; policy-only preservation of existing skills; files, directories and live/broken symlinks conflicting with managed paths; override policy rejection; missing source templates/skills; and validation failures leaving the learner project unchanged. Maintainer skills were excluded from both installation and devbox linking.

Devbox checks verified fresh links, unchanged links on repeated startup, and preservation of custom skill directories, unrelated links, and live/broken links to the old `.agents/skills/` layout. The evaluation guide previously expected migration of old links; it now reflects the current devbox behavior, which reports conflicts and preserves those entries.

Both authentication commands exited 1: Codex reported `Not logged in`, and Claude reported `loggedIn: false`. No authenticated agent session or skill picker was checked. These results establish filesystem compatibility and startup linking, not runtime discovery or tutoring behavior. Existing persistent agent accounts and learner projects were not modified.
