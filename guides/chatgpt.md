# Set up in ChatGPT

You need a paid plan (Plus or higher). Menu names can change a little.

## 1. Install it

Try A first. If you cannot find the upload screen, or you get an error, use B. Both do the same job.

### A. Add the plugin (easiest in a browser)

1. Download [job-hunt-denmark-chatgpt.zip](../downloads/job-hunt-denmark-chatgpt.zip) (tap **Download raw file**). Do not unzip it.
2. In ChatGPT, open **Plugins** and choose to add a new plugin. You should see a window called **New Plugin**.
3. Tap **Choose file**, pick the ZIP, then tap **Add plugin**.

Use the file with **chatgpt** in its name. The other ZIP is for Claude and gives the error "Plugin archive must contain...".

### B. Use a Project (works on iPad and phone)

1. Download [job-hunt-all-in-one.md](../downloads/job-hunt-all-in-one.md) (tap **Download raw file**).
2. In ChatGPT, make a new **Project** called "Job hunt".
3. Add the file to the Project.
4. Open the Project's instructions and paste:

```text
When I write job-hunt-denmark, follow the instructions in job-hunt-all-in-one.md. Follow them in every chat in this Project. My facts are in my-profile.md.
```

Always start your job chats inside this Project.

## 2. Build your profile

Start a chat, attach your old CV and write:

```text
Use job-hunt-denmark. Set me up.
```

Answer the questions. Save `my-profile.md` when you get it, and add it to the Project.

**Optional: use your LinkedIn profile too.** Good if you have no CV, or if it is old. The LinkedIn app cannot do this, so use a browser:

1. Go to [linkedin.com](https://www.linkedin.com) and sign in. On iPad or phone, use Safari or Chrome and ask for the **desktop website** in the browser menu.
2. Tap **Me**, then **View profile**.
3. Under your name, tap **Resources** (called **More** for some people).
4. Tap **Save to PDF**.
5. Attach the PDF to your chat, together with your old CV if you have one.

Does not work? Take screenshots of your profile and attach them instead.

## 3. Turn on the job check

1. **Optional:** go to **Settings > Apps** and connect **Gmail**, so the check can read your LinkedIn and Jobindex alert emails. Skip this if you do not want to use email.
2. Write:

```text
Use job-hunt-denmark. Set up my job alerts and job check.
```

3. Follow the steps. The check runs every morning at 08:00. Say so if you want another time. At the end you get a text for a scheduled task. Create it from **Scheduled**.
4. Go to **Settings > Notifications** and choose **Push**. It is free. Add **Email** only if you also want an email. For push on your phone, create the task in the phone app.
5. Run it once to test it.

The task cannot read files in your Project. That is why the text contains a short description of you. If your profile changes, ask for a new task text.

## If something does not work

| Problem | Try this |
|---|---|
| "Plugin archive must contain..." | You picked the Claude file. Use `job-hunt-denmark-chatgpt.zip` |
| It forgets the rules | Check that you are inside the Project, and write "Follow job-hunt-all-in-one.md" |
| The task cannot read Gmail | Connect Gmail again, or paste the alert email into a chat and write "Use job-hunt-denmark. What's new?" |
| You get text and no Word file | Write "Make it as Word files with the script" |
| No message with jobs | Open **Scheduled** and check that the task is active |

All done? Go to [Prompts](../prompts/README.md) for texts to copy.
