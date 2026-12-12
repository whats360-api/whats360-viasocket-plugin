# Chatbot

This page moved. The full page for this node is [chatbot.md](chatbot.md), and its Arabic twin is
[chatbot-ar.md](chatbot-ar.md).

- **The technical key is still `match_numbered_reply`.** The row was published under that name and the
  key never changed when the node was renamed to Chatbot, so existing links, bookmarks and search by
  that key still land here.
- **Live state:** action `row41he6p0oy`, version V19, record `rowgwqhgyihw` (read from the hub API on
  2026-12-12).

## History: the node as Match Numbered Reply

The row went live first as a pure matcher: it took the incoming text and a keyword map and returned
which option matched, so a flow could branch without a second trigger. It sent nothing and stored
nothing, and its page described it as "Match Numbered Reply, V1, sends nothing".

That behaviour is now part of Chatbot, which answers the message as well as matching it. The trigger
that still exposes the match as event data, without sending, is
[Numbered Option Reply](../triggers/numbered_option_reply.md): it adds `body.reply` with `matched`,
`option_label`, `option_index`, `match_mode` and `options_known`.
