"""Version435 combined retrieval with separately admitted receiver projections.

The retained417 entrypoint remains the native component router. This operator
combines frozen Source retrieval with the435 written-record projection.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
sys.path.insert(1, str(next(p for p in Path(__file__).resolve().parents
                          if (p / "apoly").is_dir()) / "apoly"))

import theory368_search as frozen
from reviewed_frontier_qualified_435 import QualifiedReviewedFrontier as ReviewedFrontier


def main(argv=None):
    parser = frozen.parser()
    # The option belongs to query, so native planning/execution cannot be redirected.
    parser._subparsers._group_actions[0].choices['query'].add_argument(
        '--reviewed-only', action='store_true', help='Retrieve reviewed written records without a Source owner')
    args = parser.parse_args(argv)
    owner = None
    try:
        inputs = [getattr(args, k, None) for k in
                  ('request', 'given', 'goal', 'overlay', 'adapters', 'axes_json', 'state')]
        if inputs.count('-') > 1:
            raise ValueError('At most one JSON input may use stdin')
        if hasattr(args, 'limit'):
            frozen.bounded(args.limit, 1, 64 if args.command == 'interfaces' else 16, 'limit')
        config, ref = frozen.load_config(args.config)
        if args.command in ('info', 'query'):
            owner = ReviewedFrontier(config)
        if args.command == 'query' and args.reviewed_only:
            if args.receiver_scope or args.polarity:
                raise ValueError('Reviewed-only retrieval has no implicit receiver portfolio binding')
            result = {'reviewed_frontier': owner.query(args.question, args.limit)}
        else:
            result = frozen.attach_declaration_cautions(frozen.dispatch(args, config), args, config)
            if args.command == 'query':
                result['reviewed_frontier'] = owner.query(args.question, args.limit)
            elif args.command == 'info':
                result['reviewed_frontier'] = owner.info()
        if owner is not None:
            owner.verify()
        print(json.dumps(dict(schema='AtlasSearchOperatorResult-v3', command=args.command,
                              configuration=ref, backend=config['backend'], data=config['data'],
                              result=result, automatic_promotions=0, atlas_mutated=False),
                         sort_keys=True, indent=2, allow_nan=False))
        return 0
    except (ValueError, TypeError, KeyError, OSError, ImportError) as error:
        print(json.dumps(dict(status='rejected', reason=str(error), automatic_promotions=0)), file=sys.stderr)
        return 2
    finally:
        if owner is not None:
            owner.close()


if __name__ == '__main__':
    raise SystemExit(main())
