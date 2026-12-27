## Summary

What changed and why (link the issue if any):

## Affected files

- Protected source (`config\`, `documentation\`, `compile.bat`, `setup.bat`, `vscode-extension\`):
- Tests / fixtures:

## Verification

- [ ] Smallest matching regression from `Agent\test_catalogue.md §6` run and passing
- [ ] `py -m unittest discover -s tests -v`
- [ ] `py tests\agent_suites\run_suites.py --mode fast`
- [ ] No generated PDFs, logs, caches, or `_scratch` committed
- [ ] `SECURITY.md` threat model reviewed if execution or package-install behaviour changed

## Notes for reviewers

Expected warnings, known limitations, or follow-up work:
