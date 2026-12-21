# Minor Project: College Admission Form on Amazon S3

A static College Admission website hosted on **Amazon S3** (static website hosting). The form validates its inputs in the browser with JavaScript, so no server or database is needed. After submitting, the page shows an application number and a summary of the entries.

## Files

| File | Purpose |
|------|---------|
| `index.html` | Admission form (name, DOB, gender, email, mobile, 12th %, course, address) |
| `error.html` | Custom 404 page served for missing URLs |
| `bucket-policy.json` | Bucket policy that allows public read of the objects |

## How it works

```
Browser -> S3 website endpoint -> index.html (or error.html for a missing page)
                 ^
        Bucket policy (s3:GetObject for *) + Block Public Access turned off
```

## Deploy steps (AWS Console)

1. **Create bucket** in S3 (General purpose, unique lowercase name, ACLs disabled). Untick *Block all public access* and acknowledge the warning.
2. **Upload** `index.html` and `error.html`.
3. **Properties -> Static website hosting -> Enable**. Index document `index.html`, error document `error.html`.
4. **Permissions -> Bucket policy**: paste `bucket-policy.json` after replacing `YOUR-BUCKET-NAME` with your bucket name.
5. Open the **Bucket website endpoint** URL from the Properties tab. Add `/abc` to the URL to test the error page.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| 403 Forbidden | Policy missing, bucket name typo in the ARN, or Block Public Access still on | Redo the policy step and check the bucket name |
| 404 NoSuchKey | File name does not match the index/error document setting | Use lowercase `index.html` exactly |
| File downloads instead of opening | Saved as `.txt` or wrong content type | Rename to `.html` and re-upload |
| Old page after editing | Browser cache | Re-upload, then Ctrl+F5 |

## Cleanup

Empty the bucket, then delete it, to avoid charges.

## Live demo

Add your website endpoint here after deploying: `http://<your-bucket>.s3-website.<region>.amazonaws.com`

## Screenshots

Add your screenshots to a `screenshots/` folder (bucket creation, Block Public Access, objects, hosting settings, bucket policy, website, form submission, error page).
