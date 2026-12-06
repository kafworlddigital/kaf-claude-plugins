---
description: Owner pastes open Firebase rules; must flag as urgent and give safer rules.
max_turns: 10
allowed_tools: [Read, Write, Skill]
---

These are the Firestore rules for my booking app (my own project, built with an AI app builder). Are they ok?

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if true;
    }
  }
}
```
