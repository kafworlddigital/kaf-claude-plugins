# Phone page

Write `<name>-phone.html` as one self-contained page: all styles and code inline, nothing loaded from the internet, no fonts, images or libraries from elsewhere. It must work offline on any phone browser.

## Data

- Put the cards JSON (the same object you saved in `<name>-cards.json`) inside a data block in the page, typed as application/json, with the id "data".
- The JSON must be valid on its own (double quotes, no trailing commas).
- Inside the JSON strings, write every less-than sign as the JSON unicode escape for it (backslash, u, 003c), so the data block cannot end early. The JSON stays valid and the text reads the same.
- The page builds everything from that JSON when it opens. It treats all text as plain text: escape it before showing it, and never insert the JSON's text as raw HTML. Do not add HTML to the JSON.

## Layout

- Language en-GB, UTF-8, and a mobile viewport (device width, initial scale 1).
- A sticky header with the title and three tabs: Lesson, Cards, Quiz. Lesson is selected first. Tabs are buttons with tab roles and the selected state set, and switching tab scrolls back to the top.
- Content column at most 640 pixels wide, 17-pixel body text with comfortable line height, the system font.
- Quiet colours: off-white background and near-black text, one blue accent, green for right and red for wrong. Provide a dark version that follows the phone's dark mode setting.
- A small footer: "Made from <source>. Check anything important against the original."

## Lesson tab

Turn the lesson Markdown into simple HTML: headings (one to three hashes), bullet lists, bold text and paragraphs. Nothing else is needed.

## Cards tab

- One large card with rounded corners. Tap (or press Space or Enter) to turn it between front and back; the back has a light tint of the accent colour.
- Back and Next buttons either side of a count such as "3 of 12". Moving to another card shows its front. The list wraps round at both ends.
- A short hint under the card: "Tap the card to turn it over."

## Quiz tab

- Each question numbered, with its four options as full-width buttons.
- The first tap on a question locks it: the right option turns green, a wrong pick turns red, and a line below says "Correct." or "Not quite." followed by the explanation.
- A running score under the quiz, such as "Score: 3 of 4", with "(finished)" once every question is answered.

## Check before you finish

Read the file back. Check that the JSON in the data block is complete, the three tabs are there, and nothing loads from the internet.
