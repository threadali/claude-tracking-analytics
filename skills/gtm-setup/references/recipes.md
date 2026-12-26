# Tag Manager recipes

Each recipe gives the push or trigger, the container parts and the test. Change names to fit the tracking plan.

## Contents
Form accepted by script. Form with a thank you page. Embedded form in a frame. Phone and email links. File download. Video. Site search. Login state. Error messages. Single page app views. Checkout on another domain. Hostname guard.

## Form accepted by script
Push from the success callback, never from the button.

```js
fetch("/api/quote", { method: "POST", body: new FormData(form) }).then(function (r) {
  if (!r.ok) return;
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ event: "generate_lead", form_name: "quote_request", lead_value: 150, currency: "USD" });
});
```

- Container. Custom event trigger `generate_lead`, one GA4 event tag.
- Test. Send with a missing field, nothing. Send correctly, one event. Press Send three times fast, still one.

## Form with a thank you page
- Container. Page view trigger where Page Path equals the thank you path exactly. Not contains, which also matches children.
- Weakness. Reload, bookmark and shared link count again.
- Better. The server adds a one time key to the page data and the push runs only when the key is present and not yet used.
- Test. Reload the page and open its address directly. Both should add nothing.

## Embedded form in a frame
The frame is a different site. The container on your page cannot see inside it.
- First choice. The form vendor's own success callback or event on the parent page.
- Second choice. The frame sends a message, the parent checks the sender's address before pushing.

```js
window.addEventListener("message", function (e) {
  if (e.origin !== "https://forms.example.net") return;
  if (e.data && e.data.type === "form_submitted") {
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: "generate_lead", form_name: "embedded_demo" });
  }
});
```

- Test. A message from any other origin pushes nothing.

## Phone and email links
- Container. Just Links click trigger where Click URL starts with `tel:`. A second for `mailto:`.
- Name. `phone_click`, `email_click`. They are interest, not leads. Call tracking or the phone log gives the lead.
- Never send the phone number a visitor typed. Your own number in the link is fine.
- Test. The header, footer, sticky button and phone width versions each give one event.

## File download
- Enhanced measurement covers common file types. Build your own only for links with no file ending.
- Container. Click URL matches the download path. Parameter `file_name` from the path.

## Video
- Container. The built in YouTube trigger covers YouTube embeds, with start, progress and complete.
- Other players need their own listener. Ask the vendor for its event names.
- Send one event name with a `video_percent` value, not one event for each quarter.

## Site search
- Results address carries the term. Set the parameter name in enhanced measurement.
- Results load by script. Push `view_search_results` with `search_term` and `results_count`.
- Strip anything shaped like an email or phone before the push.

## Login state
- Push `user_status` as `member` or `guest` in the page's first push, above the container snippet, so the first page view carries it.
- A `user_id` is an internal key that means nothing outside your database. Never an email, even hashed, unless the privacy owner has agreed.

## Error messages
- Push `form_error` with `form_name` and `error_field`. Send the field's name, never what was typed.
- Use it to read a funnel step that leaks. It is not a key event.

## Single page app views
Pick one.
- Enhanced measurement's history setting. Quick. The title can lag behind the route.
- A push on each route after the title is set, with the setting turned off.

```js
router.afterEach(function (to) {
  setTimeout(function () {
    window.dataLayer.push({ event: "virtual_page_view", page_path: to.path, page_title: document.title });
  }, 0);
});
```

- Test. Five routes give five views, with five different titles. Back and forward count too.

## Checkout on another domain
- Put every domain in the Google tag's settings, once, in GA4.
- Links built by script after load may miss decoration. Test the real button.
- The receiving site must keep the query string through its first redirect.

## Hostname guard
- Variable. A lookup table on Page Hostname. The live host gives the live ID, every other host gives the test ID.
- Result. Staging and preview copies never reach the live property, and nobody has to remember.
