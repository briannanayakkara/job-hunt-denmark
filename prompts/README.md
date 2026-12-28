# Prompts to copy

Tap the copy button on a box and paste it into ChatGPT or Claude. Install the helper first: [ChatGPT](../guides/chatgpt.md) or [Claude](../guides/claude.md).

Always start with **Use job-hunt-denmark**, so the AI knows which skill to use.

Attach `my-profile.md` to a new chat, unless it is already in your Project.

## Set up (once)

### 1. Make my profile

Attach your old CV, or write that you do not have one.

```text
Use job-hunt-denmark. Set me up. My old CV is attached if I have one. Ask me at most three questions at a time, and make my-profile.md at the end.
```

### 2. Set up alerts and the job check

```text
Use job-hunt-denmark. My profile is attached. Set up my job check for every morning at 08:00, with a notification in the app and without email.
```

Want LinkedIn jobs in the list too? Use this one:

```text
Use job-hunt-denmark. My profile is attached. Help me set up job alert emails from Jobindex and LinkedIn and connect my Gmail, one step at a time. Then set up my job check for every morning at 08:00.
```

### 3. Choose when it runs

Each run uses a little of your ChatGPT or Claude limit, so pick what suits you.

**Only when I ask.** Skip prompt 2 and use prompt 4 when you want jobs. Nothing runs by itself.

**On the days I choose:**

```text
Use job-hunt-denmark. My profile is attached. Set up my job check without email, only on (Monday and Thursday) at (08:00).
```

**Change it later:**

```text
Use job-hunt-denmark. My profile is attached. Change my scheduled job check to (weekdays / twice a day / once a week) at (time). Give me the new text if you cannot change it yourself.
```

**Stop it:**

```text
Use job-hunt-denmark. Stop my scheduled job check.
```

Then open **Scheduled** in the app and check that it is really off.

## When you want to apply

### 4. See new jobs now

```text
Use job-hunt-denmark. My profile is attached. What's new? Search the web for new jobs that fit me and show my match from 0 to 100. Read my job alert emails too if Gmail is connected. Do not create a scheduled task.
```

### 5. Check my match for one job

```text
Use job-hunt-denmark. My profile is attached. How well do I match this job? Show the score, what fits, what I am missing, and whether you would apply.

THE JOB AD:
(paste the text or link here)
```

### 6. Apply for a job

```text
Use job-hunt-denmark. My profile is attached. Apply for this job. Make a CV and a cover letter as Word files, and tell me what you changed and what I am missing.

THE JOB AD:
(paste the text or link here)
```

### 7. Make it sound like me

```text
Use job-hunt-denmark. The cover letter does not sound like me yet. Make it simpler and more personal. Keep every fact true. This is how I would say it:
(write or dictate a few sentences)
```

### 8. Draft an email to the employer

```text
Use job-hunt-denmark. Draft a short email for this job with a subject line. Do not send it. I want to: (apply by email / ask a question / follow up / say thank you)
```

### 9. I sent it

```text
Use job-hunt-denmark. I sent this application today. Update my-applications.csv and tell me when to follow up.
```

## After you apply

### 10. Follow up

```text
Use job-hunt-denmark. My application list is attached. Who should I follow up with today? Write a short message for each.
```

### 11. Prepare for an interview

```text
Use job-hunt-denmark. I have an interview. My profile, the job ad and the CV I sent are attached. Give me the likely questions, then practise with me one question at a time.
```

### 12. Update my profile

```text
Use job-hunt-denmark. My profile is attached. Add this and give me the full new file, plus a new text for my scheduled job check:
(write what is new)
```

## Update to a new version

You do not start over. Your `my-profile.md` and your application list stay the same.

1. Get the new version:
   - **Claude, installed from the GitHub link:** nothing to do if **Sync automatically** is on.
   - **Claude with a ZIP:** [switch to the link](../guides/claude.md#get-a-new-version).
   - **ChatGPT:** [swap the ZIP](../guides/chatgpt.md#get-a-new-version).
2. Do you have a scheduled job check? Open a **new chat**, attach your profile and paste this:

```text
Use job-hunt-denmark. My profile is attached. I installed a new version of the skill. Do not set me up again and do not change my profile. Update my scheduled job check to the newest task text, and keep the same days, time and Gmail choice. If you cannot change the task yourself, give me the full new text to paste.
```

3. Open **Scheduled** and check that there is only one job check.

## Test that it works

No CV needed. Download [Sara's profile](../examples/example-profile.md) (a made-up student), attach it to a new chat, and paste this with the text of the [example job ad](../examples/job-ad.md):

```text
Use job-hunt-denmark. My profile is attached. Apply for this job. Make a CV and a cover letter as Word files, and tell me what you changed and what I am missing.

THE JOB AD:
(paste the job ad here)
```

It works if you get a match score and two Word files, and it says Power BI is a weak point.

## På dansk

```text
Brug job-hunt-denmark. Min profil er vedhæftet. Søg dette job for mig: Lav et CV og en ansøgning på dansk som Word-filer. Skriv, hvad du har ændret, og hvad jeg mangler.

JOBOPSLAG:
(indsæt tekst eller link her)
```
