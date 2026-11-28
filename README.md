# GoGlobal Reddit API

Start here to identify the API operation you need for the GoGlobal Reddit workflow. Browse a versioned index of 16 documented operations in six groups, or check your key and read the first page of managed orders with a small Python client.

**[API documentation and keys](https://www.goglobal.to/docs/api)** · **[GoGlobal](https://www.goglobal.to/)** · **[Dataset](https://huggingface.co/datasets/GEOgod/goglobal-api-catalog)** · **[Open the explorer](https://huggingface.co/spaces/GEOgod/goglobal-api-explorer)**

## Start with a workflow

| Job | Offline result | GoGlobal entry |
| --- | --- | --- |
| Review Reddit opportunities | [Review worksheet](https://github.com/PRCrecluse/goglobal-reddit-discovery/blob/main/examples/review.csv) with evidence, community rules and reviewer fields | [Subreddit Finder](https://www.goglobal.to/find-my-subreddits) |
| Reconcile managed Reddit orders | [Delivery report](https://github.com/PRCrecluse/goglobal-reddit-orders-export/blob/main/examples/delivery-report.md) with order states and Reddit links to check | [List orders](https://www.goglobal.to/docs/api#list-orders) |

Copy the offline commands from the [interactive explorer](https://huggingface.co/spaces/GEOgod/goglobal-api-explorer) or read the same [recipe manifest](recipes.json) on the CLI. Run demos in a new local directory with Python 3.10 or later. They use synthetic data and require no account.

```sh
python3 goglobal_api.py recipes
python3 goglobal_api.py recipes --recipe reconcile-managed-orders
```

## Quickstart

Python 3.10 or later. The catalog runs offline.

```sh
python3 goglobal_api.py catalog
python3 goglobal_api.py catalog --category 'GEO / Reddit Discovery'
```

For the next two commands, load your key into `GOGLOBAL_API_KEY` with your usual secrets manager. The orders command requires `order:read`. Its JSON can contain order data from your account.

```sh
python3 goglobal_api.py account
python3 goglobal_api.py orders
```

The account command returns the active plan and credit balance fields. The orders sample requests five records on page one, using the documented paginated response. See [exporting all managed orders](https://www.goglobal.to/guides/export-reddit-orders-to-csv) for a complete export. The client sends the key only to the documented canonical www origin.

## Where to go next

| Task | Repository or product |
| --- | --- |
| Find posts or subreddit candidates and prepare a review list | [Reddit Discovery](https://github.com/PRCrecluse/goglobal-reddit-discovery) |
| Export all readable managed post and comment orders as CSV | [Reddit Orders Export](https://github.com/PRCrecluse/goglobal-reddit-orders-export) |
| Trace brand mentions and citations in AI search | [AI Search Lens](https://github.com/PRCrecluse/ai-search-lens) · [GoGlobal skill guide](https://www.goglobal.to/skills/geo) |

The catalog was checked against the public documentation on 2026-11-27. It lists methods, paths and documentation anchors. For current parameter types, credits, key scopes and response fields, use the linked reference. The catalog ran offline and the public API returned the expected 401 to unauthenticated read requests. Authenticated examples require your own key.
