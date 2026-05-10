from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .a2a import A2AClient
from .client import ClousClient
from .mcp import build_mcp_config


def _json_arg(value: str) -> Any:
    if value.startswith("@"):
        return json.loads(Path(value[1:]).read_text())
    return json.loads(value)


def _print(data: Any) -> None:
    print(json.dumps(data, indent=2, sort_keys=True))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="clous")
    parser.add_argument("--base-url", default=None)
    parser.add_argument("--api-key", default=None)
    sub = parser.add_subparsers(dest="resource", required=True)

    sub.add_parser("info")

    mcp = sub.add_parser("mcp")
    mcp.add_argument("action", choices=["config"])

    objects = sub.add_parser("objects")
    objects_sub = objects.add_subparsers(dest="action", required=True)
    objects_sub.add_parser("types")
    list_p = objects_sub.add_parser("list")
    list_p.add_argument("object_type")
    get_p = objects_sub.add_parser("get")
    get_p.add_argument("object_type")
    get_p.add_argument("object_id")
    create_p = objects_sub.add_parser("create")
    create_p.add_argument("object_type")
    create_p.add_argument("--data", required=True, type=_json_arg)
    update_p = objects_sub.add_parser("update")
    update_p.add_argument("object_type")
    update_p.add_argument("object_id")
    update_p.add_argument("--data", required=True, type=_json_arg)
    delete_p = objects_sub.add_parser("delete")
    delete_p.add_argument("object_type")
    delete_p.add_argument("object_id")

    agents = sub.add_parser("agents")
    agents_sub = agents.add_subparsers(dest="action", required=True)
    run_p = agents_sub.add_parser("run")
    run_p.add_argument("--data", type=_json_arg)
    run_p.add_argument("--input")
    get_run = agents_sub.add_parser("get")
    get_run.add_argument("run_id")
    wait_run = agents_sub.add_parser("wait")
    wait_run.add_argument("run_id")

    a2a = sub.add_parser("a2a")
    a2a_sub = a2a.add_subparsers(dest="action", required=True)
    a2a_sub.add_parser("manifest")
    a2a_run = a2a_sub.add_parser("run")
    a2a_run.add_argument("--data", required=True, type=_json_arg)
    a2a_status = a2a_sub.add_parser("status")
    a2a_status.add_argument("call_id")
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    client = ClousClient(base_url=args.base_url, api_key=args.api_key)

    if args.resource == "info":
        _print(client.info())
    elif args.resource == "mcp":
        _print(build_mcp_config())
    elif args.resource == "objects":
        if args.action == "types":
            _print(client.list_object_types())
        elif args.action == "list":
            _print(client.list_objects(args.object_type))
        elif args.action == "get":
            _print(client.get_object(args.object_type, args.object_id))
        elif args.action == "create":
            _print(client.create_object(args.object_type, args.data))
        elif args.action == "update":
            _print(client.update_object(args.object_type, args.object_id, args.data))
        elif args.action == "delete":
            _print(client.delete_object(args.object_type, args.object_id))
    elif args.resource == "agents":
        if args.action == "run":
            payload = args.data or {"input": args.input}
            _print(client.create_response(payload))
        elif args.action == "get":
            _print(client.get_response(args.run_id))
        elif args.action == "wait":
            _print(client.wait_response(args.run_id))
    elif args.resource == "a2a":
        origin = args.base_url.rsplit("/v1", 1)[0] if args.base_url else None
        a2a = A2AClient(base_url=origin, api_key=args.api_key)
        if args.action == "manifest":
            _print(a2a.manifest())
        elif args.action == "run":
            _print(a2a.run(args.data))
        elif args.action == "status":
            _print(a2a.status(args.call_id))
    else:
        raise SystemExit(f"Unsupported resource: {args.resource}")


if __name__ == "__main__":
    main(sys.argv[1:])
