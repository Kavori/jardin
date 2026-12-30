---
name: jardin-standard-http-api
description: "The recommended rules for the routes, status codes, errors, pages and versions of an HTTP API, with the conditions for another choice. Use it when an API has no written rule, or before its first route."
---

# Default standard: HTTP API

These are recommendations, and not one fixed text. The rule that the routes already follow comes first. Paths in this file are relative to its folder.

Before you recommend, read `../jardin-conventions/references/principle-boundary-discipline.md`, `../jardin-conventions/references/principle-type-system-discipline.md`, `../jardin-conventions/references/principle-model-the-domain.md` and `../jardin-conventions/references/principle-minimize-reader-load.md`. For the method and the form of the file, read `../jardin-conventions/SKILL.md`.

When a person called you alone, read `../jardin/references/alone.md` first: report the rule that you found and your recommendation for each point, and wait for a yes.

## When the topic exists

The repository serves an HTTP API in the REST style. A repository that only calls an API, or that serves only GraphQL or gRPC, does not have the topic.

## The recommendations

| # | Usual choice | Another choice fits better when | Then |
|---|---|---|---|
| 1 | A path names resources. A collection is a plural noun in lowercase kebab-case, followed by one id: `/orders/{order-id}/items/{item-id}`. No verb, no file extension, no trailing slash, at most three levels | The framework makes the routes from file names, or the released paths have another case | The form of the released paths |
| 2 | GET and HEAD change no state. PUT replaces the whole resource and DELETE removes it, so a repeat has the effect of one call. PATCH changes only the fields that it sends. POST creates in a collection | A search needs an input that is too long or too private for a URL | A POST to a noun such as `/order-searches`, with a line that says that it changes nothing |
| 3 | An action that no other method fits is a POST to a noun below the resource: `POST /orders/{order-id}/cancellation` | Released routes have verbs, such as `/orders/{id}/cancel` | The released form, for every action |
| 4 | The status states the outcome: 201 with Location after a create, 202 for accepted work, 204 with no body, 400 invalid input, 401 no valid credentials, 403 refused, 404 absent, 409 conflict with the current state, 429 too many requests, 5xx only for a fault of the server. An error is never sent with a 2xx status | The framework answers invalid input with 422 in every route | 422 for invalid input. The rest of the line stays |
| 5 | Every error has the one error body of the API: `application/problem+json` (RFC 9457), with a stable type, a message for a person, and the field at fault if there is one. It holds no stack trace, query, internal host name or secret | The API exists and has one or more error bodies, or a client library parses another one | One of the bodies that exist, with its fields written here: the newer one, or the one that more clients parse. Never add one more form. The ban on internals stays |
| 6 | Field and parameter names use one case: that of the existing responses, or camelCase in a new API. An instant is an RFC 3339 string with an offset. An amount of money is never a binary float, and always has an ISO 4217 currency code | The main clients are in a language with another usual case | The case of those clients, in the whole API |
| 7 | A GET on a collection is paged from its first release: a default and a maximum page size, an opaque cursor, and a next cursor that is absent on the last page. The body is an object with an array field. An unknown filter or sort field gives 400 | Users jump to a page by its number, and the list changes rarely | Pages by number, with a maximum size and a stable order. For a list with a fixed small limit: no pages, and the limit written here |
| 8 | A create is a POST to the collection, and the server assigns the id. A partial update is a PATCH with JSON Merge Patch (RFC 7396): an absent field stays, null clears it | Clients create data offline and need the id before they send it | A PUT to the id of the client, which creates or replaces |
| 9 | A POST that creates a resource or causes an effect outside the system accepts an `Idempotency-Key` header. A repeat with the same key and body returns the first result. The same key with another body is refused | The effect stays inside the system, and a natural key already refuses a second one | The unique constraint, and 409 for the repeat |
| 10 | Work that can outlast the request timeout returns 202 and the URL of an operation resource. A GET on it gives the state, then the result or the error body | All work ends in much less time than the timeout | Not applicable, with the longest measured time |
| 11 | A released route keeps its contract. To remove or rename a path, field, parameter or enum value, to add a required input, or to change a type or the meaning of a status needs a new version or a new route | The only client is in this repository and is released together with the API | The change is permitted when the same change adapts the client |
| 12 | Credentials travel in the Authorization header or a cookie, never in the path or query. A GET never returns a secret. Every route has an explicit access rule, also a public one | A link must work with no header, for example a download from an e-mail | A signed URL for one resource, with a short life |

The two columns on the right are judgement. Read them with the facts of the repository.

A mobile app that people do not update is a client with an old version, and so is a page that stays open in a browser during a release. The exception of line 11 does not hold for it.

## Signals of an existing rule, strongest first

1. A description file of the API, for example an OpenAPI document. Its paths, schemas and error responses are the rule, when the running service agrees with it.
2. A lint rule set for API descriptions. It is the standard of the repository, and you recommend only what it does not cover.
3. A guideline document, a section in the instruction file, or a decision record on versions or errors.
4. The pattern of the routes. List the routes, and count the forms per point: the case of paths, plural collections, a version prefix, the names of the paging parameters, the case of fields, the error body. A form that 8 routes in 10 follow is the rule for that point. With fewer than ten routes, it is the form of all of them, or of all but one of at least five.

The result is per point. The threshold is an estimate. With mixed forms, give each count, and recommend one for new routes.

## What only the repository can decide

Propose an answer for each one that applies, and record the decision in the file. What exists comes first: the proposed answer is for an API with no choice yet.

| Decision | Proposed answer |
|---|---|
| The version scheme | None, until an outside client exists. Then a path segment |
| The names of the paging parameters, and the largest page | `cursor` and `limit`, at most 100 |
| The form of an action | A noun below the resource |
| Money as integer minor units or as a decimal string | The same form as in the database |
| The format of an id, the filter syntax, embedding, bulk responses | The simplest one that the clients of today need |
| The authentication scheme, who can call what, and whether 404 hides a refused resource | What exists. 404 where the existence itself is private |
| Conditional requests, rate limits, the headers and the period of a deprecation | None, until a client outside the team exists |
| Hypermedia links | None |

## The file

Write `docs/standards/http-api.md` with the 12 lines and their numbers, the source of each line, and these two lines, adapted as `../jardin-conventions/SKILL.md` says:

```markdown
Test: for each route that the change adds or modifies, read only its method and path. A reader who knows HTTP predicts what it does, whether a retry is safe, and what a client receives on failure. The route fails if a prediction is wrong.
Weight: a breach of lines 2, 7, 11 or 12 blocks, and so do an error with a 2xx status (4), internals in an error (5), and an outside effect with no key (9). Every other breach goes to the list of improvements.
```

The blocking lines are those on which a client loses data, repeats a payment, breaks, or receives what it must not see.

Source: the default standard for an HTTP API of Crisol 1.0.0. The conditions are new in Jardin 1.0.0.
