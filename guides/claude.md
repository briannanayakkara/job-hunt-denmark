# Set up in Claude

You need a paid plan (Pro or higher) for the automatic job check. Menu names can change a little.

## 1. Install the skill

Easiest in a browser at [claude.ai](https://claude.ai), also on iPad. First open **Settings > Capabilities** and check that **Code execution and file creation** is on.

### A. From the GitHub link (best, can update by itself)

1. In Claude, open **Plugins** in the side menu (called **Customize** in some versions).
2. Choose **Add**, then **Add marketplace**, then **Add from a repository**.
3. Paste this link and confirm:

```text
https://github.com/briannanayakkara/job-hunt-denmark
```

4. Find **job-hunt-denmark** in the list and add it.
5. Turn on **Sync automatically** for it, if you see that choice. Then you get new versions without doing anything.

With automatic sync, Claude uses whatever is published in this repo. Leave it off if you want to choose yourself when to update.

### B. With a ZIP file

1. Download [job-hunt-denmark.zip](../downloads/job-hunt-denmark.zip) (tap **Download raw file**). Do not take the one with `chatgpt` in its name. **Do not unzip it.** If your device unzips it for you, download it again in another browser.
2. Open **Plugins**, choose **Add**, then **Upload plugin** or **Upload skill**, and pick the ZIP.
3. Check that `job-hunt-denmark` is turned on.

It is saved to your account, so it also works in the phone app.

### Get a new version

You do not start over. Your `my-profile.md` stays the same.

- **Installed from the link:** with **Sync automatically** on, you do nothing. If it is off, open the marketplace under **Plugins** and update or sync it.
- **Installed with a ZIP:** remove the old skill once, then install with the link (A). Do not keep both.
- **Using a Project:** replace `job-hunt-all-in-one.md` in the Project with the [new file](../downloads/job-hunt-all-in-one.md).
- **Scheduled job check:** its text does not update by itself. Use the [update prompt](../prompts/README.md#update-to-a-new-version).

## 2. Build your profile

Start a new chat, attach your old CV and write:

```text
Use job-hunt-denmark. Set me up.
```

Answer the questions. Save `my-profile.md` when you get it.

**Tip:** make a Project called "Job hunt" and add `my-profile.md` to it. Then you do not need to attach it each time.

See [what you need](before-you-start.md) for what the AI asks about, and for how to use your LinkedIn profile as a PDF.

## 3. Turn on the job check

1. **Optional:** connect Gmail under **Plugins** (or **Settings > Connectors**), so the check can read your LinkedIn and Jobindex alert emails. Skip this if you do not want to use email.
2. Write:

```text
Use job-hunt-denmark. Set up my job alerts and job check.
```

3. Follow the steps. The check runs every morning at 08:00. Say so if you want another time. Claude can create the scheduled task for you, or you can paste the text under **Scheduled > New task**.
4. In **Settings > Notifications**, turn on scheduled tasks. You then get a free notification in the app. Turn on scheduled task emails only if you also want an email.
5. Run the task once to test it. You find every result under the task's **History**.

## If something does not work

| Problem | Try this |
|---|---|
| The ZIP is refused | Download it again and do not unzip or rename it |
| Claude does not use the skill | Start your message with "Use job-hunt-denmark" |
| No upload option | Use the **Backup way** below |
| No message with jobs | Look under **Scheduled**, open the task and check **History** and notifications |

**Backup way:** make a Project, add [job-hunt-all-in-one.md](../downloads/job-hunt-all-in-one.md) to its files, and write this in the Project instructions:

```text
When I write job-hunt-denmark, follow the instructions in job-hunt-all-in-one.md. Follow them in every chat in this Project. My facts are in my-profile.md.
```

All done? Go to [Prompts](../prompts/README.md) for texts to copy.
