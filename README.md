# DevKit Lite

DevKit Lite is an early-stage, dependency-free Python CLI for getting a quick overview of a source repository. It counts file types and checks for a top-level README and license.

## Status

Version 0.1 provides a working scanner and JSON output. More detailed reporting and configurable exclusions are planned.

## Quick start

Requires Python 3.10 or newer. From the repository root, run:

```sh
python -m devkit_lite .
python -m devkit_lite path/to/project --json
```

To install the command locally, run `python -m pip install -e .`.

The scan reads file names and metadata, not file contents. It skips common dependency and build directories, Git metadata, and symbolic links. Reports include untracked files outside excluded directories.

## Development

Run `python -m unittest discover -v` from the repository root.

## Roadmap

- Add configurable ignore patterns.
- Add optional Markdown report export.
- Extend checks for common test layouts.

## Contributing

Issues and focused pull requests are welcome. Include a reproduction or test when reporting a bug. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE).
