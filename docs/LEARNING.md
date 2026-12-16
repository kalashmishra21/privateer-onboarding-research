# Questions to defend the prototype

## Plugin and catalog module

1. **Why embed the catalog?** `AddReferenceCatalogs` loads the educational YAML from the plugin binary, so this offline exercise does not depend on a registry. Published catalogs should usually use pinned `AddCatalogs` coordinates and the install cache instead.
2. **Why does the requirement ID appear in two files?** The Gemara catalog declares `EDU.Fixture.C01.AR01`; the typed step map uses that exact key to bind `checkLicense`. A mismatch can leave a requirement unevaluated.
3. **Why use a typed step?** `AddEvaluationSuiteTyped` adapts `func(fixturePayload)` to Gemara's step signature and preserves the function identity in results. The loader and step then share an explicit payload contract.
4. **Why is missing LICENSE a failure while an unreadable directory needs review?** A successful directory listing is evidence of absence. A failed listing does not establish whether the file exists. The step reports the uncertainty instead of silently passing or failing.
5. **Does `Passed` certify an Apache license?** No. The requirement only checks that a file named `LICENSE` contains non-whitespace text in a synthetic directory. It does not parse terms or make a legal claim.

## Evidence and tutorial module

1. **What is the oracle?** `scenarios/scenarios.json` records the expected result before execution. The fixture inventory and SHA256 hashes constrain the input. Expected values are predictions until a human records actual output.
2. **Why compare direct `debug` and `pvtr run`?** They exercise the same plugin through different execution routes. A disagreement can reveal configuration, invocation or result-handling friction, but needs root-cause investigation before being called a bug.
3. **Why are exit status and requirement result separate?** CORE's local plugin integration documentation notes that direct `debug` can exit 0 when a control fails. A status alone does not describe the assessment.
4. **Why hash the patch as well as record a base SHA?** The research worktree has uncommitted changes. Its base SHA identifies the starting repository, while the patch and binary hashes identify the code actually evaluated.
5. **What can three synthetic scenarios prove?** They can check this one educational contract on a pinned setup. They cannot establish onboarding effectiveness, platform-wide reliability, production compliance or user completion times.
