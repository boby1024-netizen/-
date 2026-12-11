# 이 폴더의 스킬

AI 직원이 쓰는 Claude 스킬 16개를 저장소 안에 넣어 두었다. 이 저장소에서 Claude Code를 열면 따로 설치하지 않아도 바로 쓸 수 있다.

2026-12-11에 아래 설치 명령을 빈 폴더에서 실제로 실행해 16개 모두 설치되는 것을 확인했다.

| 스킬 | 받은 곳 | 받은 버전 | 라이선스 | 설치 명령 (다른 컴퓨터에 따로 깔 때) |
|---|---|---|---|---|
| emails, pricing, content-strategy, lead-magnets, ad-creative, cro, social, video | coreyhaines31/marketingskills | 2c919ba (2026-12-10) | MIT | `npx skills add coreyhaines31/marketingskills --skill 스킬이름 -a claude-code` |
| process-doc, runbook, process-optimization | anthropics/knowledge-work-plugins (operations) | ac1fedc (2026-12-08) | Apache-2.0 | `claude plugin marketplace add anthropics/knowledge-work-plugins` 다음 `claude plugin install operations@knowledge-work-plugins` |
| review-contract, compliance-check | anthropics/knowledge-work-plugins (legal) | ac1fedc (2026-12-08) | Apache-2.0 | `claude plugin install legal@knowledge-work-plugins` |
| docx, xlsx | anthropics/skills (document-skills) | c82f95b (2026-12-04) | 각 폴더의 LICENSE.txt | `claude plugin marketplace add anthropics/skills` 다음 `claude plugin install document-skills@anthropic-agent-skills` |
| internal-comms | anthropics/skills (example-skills) | c82f95b (2026-12-04) | 폴더의 LICENSE.txt | `claude plugin install example-skills@anthropic-agent-skills` |

알아 둘 점

- `/plugin ...`으로 시작하는 명령은 Claude Code 대화창 안에서만 된다. 터미널에서는 같은 내용을 `claude plugin ...`으로 쓴다. 위 표는 터미널용이다.
- 플러그인으로 따로 설치하면 같은 스킬이 두 번 잡힌다. 이 저장소 안에서는 설치하지 않아도 된다.
- 스킬을 최신으로 바꾸려면 위 명령으로 다시 받아 이 폴더에 덮어쓴다.
- 마케팅 스킬은 `.claude/product-marketing.md`를, 계약 검토 스킬은 `company/legal.local.md`를 먼저 읽고 일한다.
