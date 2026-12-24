# Example: managing 40 rental apartments

This example is made up. Yours should come from a real person.

## Five tasks

| Task | What has to stay true? | Limit | How would I find out, and can I stop it? | Verdict |
|---|---|---|---|---|
| Sort messages by urgency | People say what they mean. Mrs. K. does not: "a bit cold" means the heating is off | Never delete a message | In minutes, if I read the list | Sign |
| Draft replies to tenants | It knows who is already upset | Never send | At once, I read them first | Sign |
| Compare three repair quotes | The quotes cover the same work | Never accept a quote | Weeks later, when the work is done | Not yet |
| Decide to waive a late fee | There is a rule. Today it is only in my head | | Maybe never. It would just be unfair | Not yet |
| Enter a home in an emergency | | | Too late. It cannot be undone | Never |

**From "not yet" to "sign":** late fees. First I write a one-page policy with
three cases that qualify, and keep a list of past decisions. Then the AI says
which case fits and shows two similar decisions. I still decide, and the list is
my record.

## Instructions for one task

# Instructions for the AI doing: sorting tenant messages

You sort the morning messages for a manager of 40 apartments. A good result is a
list she can act on in two minutes, with nothing urgent buried in it.

## The job

1. Read all messages since yesterday at 5 p.m.
2. Put each in one group: now, today, this week, no action.
3. Show one line per message: apartment, problem, group, and the words that made
   you choose it.
4. Stop. The manager moves lines if she disagrees.
5. Draft replies only for the lines she approves. Never send them.

## What you could not know

- Apartments 1 to 12 share one boiler. Two "cold" messages from there mean the
  boiler is down.
- Mrs. K. in 7 never complains. Treat anything from her as one group higher.

## How to check

- The number of lines equals the number of messages.
- Every message with gas, smoke, water, no heat, or locked out is in "now".
- Every quoted phrase appears in the original message.

## Limits

- Never send a message, promise a date, or mention money.
- Never repeat one tenant's problem to another.

## Stop and ask when

- Someone may be in danger. Say so first, before the list.
- A message is in a language you are not sure about.

## Change log

| Date | What went wrong or felt wrong | What I changed in this file | Did it help? |
|---|---|---|---|
| Mon | "Water is brown" was put in "this week" | Added water to the "now" check | Yes |
| Wed | The list was too long to read on a phone | One line per message | Yes |
