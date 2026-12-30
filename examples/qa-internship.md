# A QA internship, from shortlist to interview

Try the decisions below with pen and paper. The jobs, dates, pay and candidate are fictional. [Play the résumé exercise](https://zhisuda-skills.prettylace32.chatgpt.site/?lang=en&from=github-case) or [用中文练习](https://zhisuda-skills.prettylace32.chatgpt.site/?lang=zh&from=github-case).

## Which advert would you open first?

It's 4 March 2027. You want a QA internship in Leeds, at least £15 per hour, working with Python. All three ads mention checking customer IDs with Python.

| Job | Pay per hour | Closing date | [Job Finder](https://skillhq.dev/skills/haltzero/zhisuda-job-finder) result |
| --- | --- | --- | --- |
| Pine Index | £16–18 | 8 March | Shortlist. The entire range clears £15. |
| Iris Grove | £13–17 | 10 March | Verify. The range straddles £15. |
| Moon Ledger | £16–19 | 3 March | Exclude. The deadline has passed. |

A useful question for Iris Grove is “For an intern starting in March, what determines the starting rate? I’m looking for at least £15 per hour.”

## What can you put on the résumé?

Your course notes say you wrote a Python script to check 120 synthetic records for missing IDs. The interviewer later asks about deployment.

- **Keep** “Checked 120 synthetic records for missing IDs using a Python script.”
- **Ask for evidence** before claiming you fixed 120 errors. How many rows had a problem? Did you correct them, and how did you verify that?
- **Leave open** deployment experience. Running a local script gives you no evidence of deploying it.

Try this with [Resume Fit & Review](https://skillhq.dev/skills/haltzero/zhisuda-resume-fit-review) and a redacted draft.

> Compare each requirement with my notes. Put the exact original phrase next to each proposed edit. Flag anything you can’t support and let me approve each change.

## What will the interviewer ask next?

In a practice round with [Interview Coach](https://skillhq.dev/skills/haltzero/zhisuda-interview-coach), you answer “I wrote a Python script to flag missing IDs.” Your answer mentions an action but gives no outcome. The follow-up asks what changed and how you checked it.

Suppose you haven’t checked the output against labelled data yet. Say so. You can then explain how you **would** test a missing key, an empty string and a valid ID. Keep a Kubernetes deployment question hypothetical unless you have an example of your own.

## What’s due today?

On 5 March, Pine Index invites you to an interview on 9 March. Use the [free Application Tracker](https://skillhq.dev/skills/haltzero/zhisuda-application-tracker) to replace the old portal reminder.

| When | Action |
| --- | --- |
| 5 March | Ask Iris Grove about the starting rate. |
| 9 March | Prepare to walk through the Python check for Pine Index. |

The original “check application status” reminder drops out of today’s queue. Keep the updated ledger for your next session.

## 中文速览

假设目标时薪至少 £15。三个岗位里，£16–18 且尚未截止的优先看，£13–17 的先确认起薪，已截止的排除。简历写清 Python 脚本检查了 120 条模拟数据，修复数量要另找证据。练习面试时把已做的检查和计划补做的测试分开。拿到面试邀请后，把旧的查进度提醒换成准备讲解项目的新任务。

---

**How we checked the example.** We ran the optional v1.0.0 Python helpers locally with synthetic inputs. They checked the three job categories, the follow-up and hypothetical interview modes, and the two remaining tasks. The résumé edit and recruiter question are illustrative. The helper tests made no AI calls and submitted no applications. This walkthrough was written with AI assistance. Each skill uses a compatible agent, and your agent’s own fees may apply.
