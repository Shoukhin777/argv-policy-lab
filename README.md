# Argument Vector Policy Lab

Created and owned by Shoukhin.

Evaluate structured argument vectors against an explicit finite allowlist of exact argument sequences with per-rule approval requirements.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "rules": [
    {
      "id": "example-check",
      "argv": [
        "sample-check",
        "--summary"
      ],
      "approval_required": true
    }
  ],
  "request": {
    "argv": [
      "sample-check",
      "--summary"
    ],
    "approved": false
  }
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the modeled gate passed or files match, 1 means findings or insufficient evidence, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Rules containing unique IDs, exact nonempty argv arrays and approval-required booleans; a requested argv and boolean approval observation. |
| Output | Deny-by-default policy decision, reason code and matching rule ID, without echoing command arguments. |
| Limitations | Educational pure policy decision only. Does not execute, resolve or validate executable identity, trust approval claims, prevent symlink races, shell injection in downstream systems or establish a security boundary. Actual brokers must independently authenticate approval, pin executable identity, constrain environment and avoid shell execution. |

Use synthetic or authorized inputs. Read the source and examples before integrating. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Automation #PolicyEngine #CommandSafety #AiAgents #Security #Python #UnlimitedbdLabs #OpenSource #OfflineTools

## License
MIT. See LICENSE.
