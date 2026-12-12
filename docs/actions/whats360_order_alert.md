# Whats360 Order Alert

<!-- hand-added page. The node is published in the app but not in the manifest export of 2026-12-10, so this page is written by hand. Keep it when the manifest is regenerated. -->

- key: `whats360_order_alert`
- type: action (CREATE / Add)
- version: V4 published (action `rowgdsb0c1e3`, version `rowrrpnminbu`, public, L1_VERIFIED)
- history: V1 was the first published version. V2 made the three path fields accept either a JSONPath or an already-resolved value, because the builder turns a typed dotted path into a variable chip. V4 is the current version and adds the one-connection-one-account paragraph to the item's description.

## What it does

Turns the store payload a webhook trigger received into the five values the send actions need: phone, name, message, media_url and media_type. Example: Shopify posts a new order at Whats360 Webhook, this node reads the customer's phone and name and fills the order number and total into your message, then Send Text Message sends it and Send Document sends the invoice. It receives nothing itself: Whats360 Webhook receives the store event and this node only translates it. It does not send, it does not write anything back to the store, and it holds no device and no connection.

يحوّل بيانات المتجر اللي وصلت على الويب هوك لخمس قيم جاهزة للإرسال: phone وname وmessage وmedia_url وmedia_type. هو ما بيستقبلش حاجة بنفسه — Whats360 Webhook هو اللي بيستقبل، والنود دي بتترجم بس، وما بتبعتش وما بتكتبش حاجة في المتجر.

## Setup, in four steps / الإعداد في أربع خطوات

1. **Add a webhook trigger and copy its URL.** / ضيف تريجر ويب هوك وخد رابطه.
   In the flow, add the webhook trigger (Whats360 Webhook or the generic webhook), then copy the URL it shows.
   جوه الفلو، ضيف تريجر الويب هوك (Whats360 Webhook أو الويب هوك العام)، وبعدها انسخ الرابط اللي بيظهر.

2. **Give that URL to the store.** / ادّي الرابط للمتجر.
   In the store's webhook settings, create a webhook for the order-created event and paste the webhook URL. The store now posts each new order there.
   في إعدادات الويب هوك بتاعة المتجر، اعمل ويب هوك على حدث إنشاء الطلب والصق رابط Whats360 Webhook. المتجر بيبعت كل طلب جديد هناك.

3. **Add Whats360 Order Alert and pick the template.** / ضيف نود Whats360 Order Alert واختار القالب.
   Map **Source data** to Whats360 Webhook body. Pick Shopify, WooCommerce or Custom, and fill the three path fields only if you need different ones.
   اربط **Source data** بجسم الطلب اللي جاي من Whats360 Webhook. اختار Shopify أو WooCommerce أو Custom، واملأ خانات المسارات التلاتة بس لو محتاج مسارات مختلفة.

4. **Add the send action and map the outputs.** / ضيف أكشن الإرسال واربط المخرجات.
   Chat ID from `phone`, Message from `message`, and for media the URL field from `media_url`. One send action per output you need.
   خانة Chat ID من `phone`، وخانة الرسالة من `message`، ولو فيه ميديا خانة الرابط من `media_url`. أكشن إرسال لكل مخرج محتاجه.

**The webhook URL comes from Whats360 Webhook, never from this node.** The node has no URL field and cannot make one: Whats360's `hookurl` only records an address, it does not forward events, so a whats360.live URL cannot stand in for Whats360 Webhook. The address the store is given is the Whats360 Webhook's URL.

**رابط الويب هوك جاي من Whats360 Webhook، مش من النود دي.** النود ما فيهاش خانة رابط وما تقدرش تعمل واحد: `hookurl` في Whats360 بيسجّل العنوان بس وما بيمررش الأحداث، فرابط whats360.live ما ينفعش يبقى بديل للتريجر. العنوان اللي المتجر بياخده هو رابط Whats360 Webhook.

**One connection, one account / اتصال واحد لحساب واحد.** One ViaSocket connection is tied to a single Whats360 account. That account may hold several devices, and the sending device is chosen per send action. A flow can use more than one connection, one per node, so a flow can send from two different Whats360 accounts. Each node stores the connection you pick for it.
*How we know:* two Google Sheets nodes on two different Google accounts in one flow ran green in a single run and each returned its own account's data, and two Whats360 nodes in one flow each saved a different connection reference. The earlier claim that a flow runs on one account came from a misread of the builder, not from a test.
*How we know:* one flow run on a multi-device account sent from two different devices in the same run, Send Text from one device and Send Image, Audio and Document from another, all to the same recipient, and the receiving inbox showed two separate threads, one per sending number. All six steps were green in that run. The send action's Device field is a required single-select that lists every device on the account.

الاتصال الواحد في باي سوكيت بيتبط بحساب وتس 360 واحد. الحساب ده ممكن يكون فيه أكتر من جهاز، وبيتحدد الجهاز المرسل في كل أكشن على حدة. والفلو ممكن يستخدم أكتر من اتصال، واحد لكل نود، فالفلو الواحد يقدر يبعت من حسابين وتس 360 مختلفين. وكل نود بتحفظ الاتصال اللي بتختاره ليها.
*إزاي عرفنا:* نودين Google Sheets على حسابين جوجل مختلفين في فلو واحد اشتغلوا خضر في تشغيل واحد وكل واحدة رجّعت بيانات حسابها، ونودين Whats360 في فلو واحد كل واحدة حفظت مرجع اتصال مختلف. والكلام القديم إن الفلو بيشتغل على حساب واحد كان قراءة غلط في المحرر، مش نتيجة اختبار.
*إزاي عرفنا:* تشغيل واحد على حساب فيه أكتر من جهاز بعت من جهازين مختلفين في نفس التشغيل، Send Text من جهاز وSend Image وAudio وDocument من جهاز تاني، وكلهم لنفس المستقبل، وصندوق الوارد عند المستقبل عرض محادثتين منفصلتين، واحدة لكل رقم مُرسل. وكل الست خطوات كانت خضراء في التشغيل ده. وخانة Device في أكشن الإرسال إلزامية واختيار واحد وبتعرض كل أجهزة الحساب.

## Fields / الحقول

| field | label | type | required | what it is | example |
|---|---|---|---|---|---|
| `template` | Template | dropdown | yes | The store the payload comes from. It supplies the default paths when a path field is empty. | `shopify` |
| `source_data` | Source data | string | yes | Whats360 Webhook request body. Map it here; the node reads everything else out of it. | `body` |
| `phone_path` | Phone path | string | no | A path into Source data that leads to the phone. Empty means the template's path. | `$.customer.phone` |
| `name_path` | Name path | string | no | A path into Source data that leads to the customer name. Empty means the template's path. | `$.customer.first_name` |
| `message` | Message | string | yes | The text to send, with `{{name}}`, `{{order}}` and `{{total}}`. Values come from the payload. | `Order {{order}} for {{name}} is confirmed, total {{total}} EGP.` |
| `media_path` | Media path | string | no | A path to a media URL, an invoice or a shipping label. Leave empty for text only. | `$.invoice_url` |
| `country_code` | Country code | string | no | Added to a number that starts with 0. Defaults to `20`. | `20` |

What each template reads when its path fields are empty:

| template | phone | name | order | total |
|---|---|---|---|---|
| `shopify` | `customer.phone` | `customer.first_name` | `order_number` | `total_price` |
| `woocommerce` | `billing.phone` | `billing.first_name` | `number` | `total` |
| `custom` | you set it | you set it | `order` | `total` |

## Returns / المخرجات

| path | type | what it carries | how the next node uses it |
|---|---|---|---|
| `phone` | str | The phone after normalisation: `+`, spaces and dashes removed, and a leading `0` replaced by the country code. `+20 123 456 7890` becomes `201030741766`. | the send action's Chat ID |
| `name` | str | The customer name, or empty when the payload has none. | fills `{{name}}`; also usable in a text node |
| `message` | str | Your message with `{{name}}`, `{{order}}` and `{{total}}` filled in. A placeholder with no value is left as written. | the send action's Message or Caption |
| `media_url` | str | The media URL the payload pointed at, or empty. | the Image, Video, Audio or Document URL field |
| `media_type` | str | `image`, `video`, `audio` or `document`, read from the file extension; empty when there is no media. | picks which send action the branch runs |

## Error messages, verbatim

| message | when it appears | what to do |
|---|---|---|
| `Source data is required.` | Source data is empty. | Map Whats360 Webhook request body into Source data; the node reads nothing else without it. |
| `Message is required.` | Message is empty. | Write the text, with `{{name}}`, `{{order}}` and `{{total}}` where you want payload values. |
| `Source data is not a JSON object. Map Whats360 Webhook request body here.` | Source data is not an object and does not parse into one. | Map the body itself, not a text field inside it; the store posts an object and the node needs the object. |
| `Phone path is required with the Custom template. Enter the path to the phone, e.g. $.customer.phone.` | Custom template with an empty Phone path. | Set Phone path, or switch to the template that matches the store. |
| `<Label> path "<path>" found nothing in the payload. Available top-level keys: <keys>.` | A path resolves to nothing. `<Label>` is `Phone`, `Name` or `Media`, and `<keys>` lists the payload's top-level keys. | Read the key list in the message and point the path at one of them; that list is the payload you actually got. |
| `Phone path "<path>" has no digits in it. The value was "<value>".` | The phone path resolved, but the value carries no digits. | The path landed on the wrong field. Point it at the field that holds the number. |

The error names the path that failed and the keys that exist, so a wrong path is a one-line fix rather than a hunt through the payload.

## Limits and traps

**The three path fields take a path or the value itself.** A JSONPath like `$.customer.phone` works, and so does an already-resolved value like `201030741766`. That second form is the one to use when the builder will not keep a typed path: it converts any dotted text typed into a path field into a variable chip, so a typed path can arrive as `body.customer.phone` and find nothing.
*How we know:* the field help on the published version says "or map the phone itself", and V2 was built for exactly that reason.

**Media path needs the value, not a typed path.** Map the URL into Media path, or pass it as the value. In V1 the field did not keep a value at all, so `media_url` came back empty and a media step had to take the URL from Whats360 Webhook body; that is what the value form fixes.
*How we know:* the V1 run returned an empty `media_url` and the Document step used the Whats360 Webhook's URL instead.

**Custom works the same way as the other two templates.** Hand the path fields the values, or pick Shopify or WooCommerce so the store's own paths apply. The node refuses to run with the Custom template and an empty phone path, and says so.

**One message per run, and the flow's time budget.** This node runs once per trigger event and produces one set of values. Sending to a list is not its job: the campaign actions own bulk, and a flow is aborted at 50 seconds.

## Worked example: a Shopify order

The store posts this at the webhook URL:

```json
{
  "order_number": 1042,
  "total_price": "540.00",
  "currency": "EGP",
  "customer": { "first_name": "Ahmed", "phone": "+20 123 456 7890" },
  "invoice_url": "https://example.com/invoice-1042.pdf"
}
```

With Template `shopify`, Source data `body`, and Message `Order {{order}} for {{name}} is confirmed, total {{total}} EGP.`:

| output | value |
|---|---|
| `phone` | `201030741766` |
| `name` | `Ahmed` |
| `message` | `Order 1042 for Ahmed is confirmed, total 540.00 EGP.` |
| `media_url` | empty when Media path is empty (the payload's `invoice_url` is not read by the template); map the URL value into Media path on V4 |
| `media_type` | empty when there is no media |

## Worked example: a WooCommerce order

```json
{
  "number": "1043",
  "total": "310.00",
  "billing": { "first_name": "Mona", "phone": "01098765432" },
  "meta_data": []
}
```

With Template `woocommerce` and the same message:

| output | value |
|---|---|
| `phone` | `201030741766` (the leading `0` replaced by `20`) |
| `name` | `Mona` |
| `message` | `Order 1043 for Mona is confirmed, total 310.00 EGP.` |
| `media_url` | empty |

## What it does not do

- It does not receive: Whats360 Webhook receives, this node reads what Whats360 Webhook got.
- It does not send: map its outputs into Send Text Message, Send Image, Send Video, Send Audio or Send Document.
- It does not talk to the store's API: no order is fetched, no order is updated, and no key is needed.
- It cannot stand in for a webhook URL: `hookurl` records an address, it does not forward events.

## Where it fits / مكانها في الفلو

The only translator on the plug and the only node that is not a send and not a trigger. It sits
between a webhook trigger and the send actions: trigger receives the store event, this node turns it
into the five values, the send actions deliver them. It cannot be the first step, because it has no
event of its own. [The node map](../reference/node-map.md) shows the order and what each node hands
on.
