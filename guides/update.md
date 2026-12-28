# Update to a new version

You do **not** set up your profile again. It takes about 5 minutes.

## 1. Save your profile first

Check that `my-profile.md` is in your own files. If you cannot find it, open the chat where you made it and write:

```text
Give me my full my-profile.md as a file to download.
```

If you have a scheduled job check, open it under **Scheduled** and copy its text into your notes, just in case.

## 2. Get the new version

| How you installed it | What to do |
|---|---|
| **ChatGPT, ZIP** | Download the [new ChatGPT ZIP](../downloads/job-hunt-denmark-chatgpt.zip) and upload it the same way as before |
| **ChatGPT, skill made with a prompt** | Remove that skill, then add the [new ChatGPT ZIP](../downloads/job-hunt-denmark-chatgpt.zip) |
| **Claude, GitHub link** | Nothing, if **Sync automatically** is on. If not, open the marketplace under **Plugins** and update or sync it |
| **Claude, ZIP** | Remove the old skill, then [install with the GitHub link](claude.md#1-install-the-skill). Later versions can then come by themselves |
| **A Project** | Replace only `job-hunt-all-in-one.md` with the [new file](../downloads/job-hunt-all-in-one.md) |

**When you upload a new ZIP over an old one:**

- It asks to replace or update: say yes.
- You now have two called job-hunt-denmark: remove the old one.
- You get an error: remove the old one, then upload the new ZIP.

Always download the ZIP again. The one already on your device is the old version.

## 3. Check that you have the new version

Open a **new chat** and write:

```text
Use job-hunt-denmark. What do you do with a job you find in search results but cannot open?
```

You have version 1.1.0 or newer if it says it lists the job as **"Not checked"**. If it says it leaves the job out, it still uses the old version.

## 4. Update your scheduled job check

Skip this if you do not have one. The text inside a scheduled task never updates by itself. Open a **new chat**, attach your profile and paste:

```text
Use job-hunt-denmark. My profile is attached. I installed a new version of the skill. Do not set me up again and do not change my profile. Update my scheduled job check to the newest task text, and keep the same days, time and Gmail choice. If you cannot change the task yourself, give me the full new text to paste.
```

Then open **Scheduled** and check that there is only **one** job check.

## Will I lose anything?

No. The skill only holds instructions, not your information. Your profile, CVs, application list and chats are stored in your own files and your ChatGPT or Claude account.

Only remove the skill or plugin itself. Do not delete your Project, your chats or your scheduled task.

## What is new

- **1.1.0:** Finds more jobs. Jobs the AI sees in search results but cannot open are now listed as "Not checked". It is also clearer that Jobindex may be searched.
- **1.0.0:** First version.
