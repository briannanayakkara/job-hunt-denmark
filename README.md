# Job Hunt Denmark

An AI helper for students and graduates looking for a job in Denmark. It works in **ChatGPT** and **Claude**, on iPad, phone and computer. You do not need to code.

**What it does**

1. Reads the CV you already have, asks you simple questions, and saves it all as a profile you can reuse
2. Looks for new jobs every morning at 08:00 and sends a notification to your phone. You can choose another time
3. Shows how well you match each job, from 0 to 100, with what fits and what is missing
4. When you choose a job, changes your CV and writes a cover letter for it, ready to use, in Danish or English
5. Drafts an email to the employer when you need one
6. Keeps track of what you sent and when to follow up

It never invents experience, and it never sends anything for you. You always read and send it yourself.

## Get started (about 20 minutes, once)

You need a paid ChatGPT or Claude account, and nothing else. Notifications are free and come from the ChatGPT or Claude app.

**Email is optional.** If you connect Gmail, the helper can also read your job alert emails, which is how it finds LinkedIn jobs. You can start without it and add it later.

| | |
|---|---|
| **Before you start** | [What you need to have ready](guides/before-you-start.md) |
| **1. Install it** | [I use ChatGPT](guides/chatgpt.md) or [I use Claude](guides/claude.md) |
| **2. Build your profile** | Attach your old CV and write: **Use job-hunt-denmark. Set me up.** |
| **3. Turn on the job check** | Write: **Use job-hunt-denmark. Set up my job alerts and job check.** It runs every morning at 08:00 unless you choose something else |

**Already using it?** See [how to update to the new version](guides/update.md). You do not set up your profile again.

## When you get new jobs (about 10 minutes)

1. Read the message, look at your match for each job, and pick one.
2. Open a chat, attach `my-profile.md`, paste the job link or text and write: **Use job-hunt-denmark. Apply for this job.**
3. Read the CV and letter, fix what does not sound like you, and send them.
4. Write: **Use job-hunt-denmark. I sent it.**

For LinkedIn jobs, copy the text of the ad into the chat. Do the same for any other ad the AI cannot open.

## Where the jobs come from

| Site | How the AI finds jobs there |
|---|---|
| **LinkedIn** | From your alert emails, if you connect Gmail, or from ads you paste. The AI never opens or searches LinkedIn, because LinkedIn does not allow bots and may restrict your account |
| **Jobindex** | From a web search, and from your alert emails if you connect Gmail. The AI cannot always open the pages |
| **Jobnet, Jobbank, university and company pages** | From a web search |

**"Not checked"** next to a job means the AI saw it in search results but could not open the page. Open the link yourself to see if the job is still open. The match score is then only an estimate.

For the most jobs from LinkedIn and Jobindex, connect Gmail and turn on their free job alerts.

## Things you can write

Ready-made texts to copy: **[Prompts](prompts/README.md)**. Short versions also work. Start with **Use job-hunt-denmark**, then write:

| Write this | You get |
|---|---|
| Set me up | Your profile |
| What's new? | New jobs with your match, any time you ask |
| How well do I match this job? | Your score, what fits and what is missing |
| Change how often I get jobs | A new schedule |
| Apply for this job | CV and cover letter |
| I sent it | Updated application list |
| Prepare me for the interview | Likely questions and practice |
| Draft an email to the employer | A text you can copy and send yourself |
| Write a follow-up | A short message to the employer |

Danish works too: "Søg dette job", "Lav min profil", "Hvad er der af nye job?"

## Keep your data private

- **Never upload your CV or profile to this GitHub page.** It is public. Keep them in your own Files, Drive or Project.
- Never give the AI your CPR number, MitID, passport number or bank details.
- Use a separate Gmail address for job alerts, so the AI does not need your private inbox.
- You can choose in your ChatGPT or Claude settings whether your chats may be used for training.

## Good to know

- **Cost:** nothing extra. It runs inside your own ChatGPT or Claude plan and uses some of your usage limit. To use less, run it on fewer days or only when you ask. See [Choose when it runs](prompts/README.md#3-choose-when-it-runs).
- Found a job? Stop the scheduled check, because it keeps running until you do.
- AI makes mistakes. Check names, dates and facts before you send.
- Some ads ask you not to use AI, or to say if you did. Follow the ad.
- If you have a residence permit or get SU, check your limits at [nyidanmark.dk](https://nyidanmark.dk) and [su.dk](https://www.su.dk).
- This project is not connected to OpenAI, Anthropic, LinkedIn or Jobindex.

## What is in here

```text
downloads/   The files you install
guides/      Setup for ChatGPT and Claude
prompts/     Texts to copy and paste
examples/    A made-up student, so you can see the result
skill/       The source of the skill
plugin/      A copy that Claude installs from the GitHub link
build.py     Rebuilds downloads/ and plugin/ after a change in skill/
```

Want to improve it? Edit the files in `skill/`, raise the version in `build.py`, run `python build.py`, and commit.

License: [MIT](LICENSE)
