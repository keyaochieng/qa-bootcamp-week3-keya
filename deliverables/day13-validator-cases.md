# Day 13 — Validator cases

Before writing the tests, I listed these cases in plain English:

| Input | Expected result |
| --- | --- |
| Amina has `settings.notifications` set to `true`. | `is_notified` returns `True`. |
| Brian has no `settings` key. | `is_notified` returns `False`. |
| Chebet has `settings` but no `notifications` key. | `is_notified` returns `False`. |
| My extra case: a profile has `settings` set to `None`. | `is_notified` handles the missing/invalid settings value and returns `False`. |
| Dina2 has notifications explicitly set to `false`. | `is_notified` returns `False`. |

