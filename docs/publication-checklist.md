# Publication checklist

Use this checklist after reviewing every public file.

## 1. Final local review

- Run `python scripts/validate_profile.py`.
- Open `README.md` in a Markdown preview.
- Open each image in `assets/`.
- Confirm the contact method is acceptable.
- Confirm the screenshots contain demonstration data only.
- Keep the separate `freelance-sales-kit` folder private.

## 2. Create the GitHub repository

1. Sign in to GitHub as `88artin`.
2. Open <https://github.com/new>.
3. Set the repository name to exactly `88artin`.
4. Choose **Public**.
5. Do not add a README, `.gitignore`, or license on GitHub; those files already
   exist locally.
6. Create the repository.

GitHub displays the README from a public repository whose name exactly matches
the account username on the account profile.

## 3. Commit the profile

Open PowerShell in the `88artin` folder, then run:

```powershell
git init
git add .
git commit -m "feat: publish developer portfolio"
git branch -M main
```

## 4. Add the remote

```powershell
git remote add origin https://github.com/88artin/88artin.git
```

If `origin` already exists, inspect it with `git remote -v` before changing
anything.

## 5. Push

```powershell
git push -u origin main
```

## 6. Verify after publication

- Visit <https://github.com/88artin>.
- Check the banner, both project cards, and both screenshots.
- Test every repository and release link.
- Test the GitHub Issues contact link.
- Check the profile on a narrow/mobile viewport.
- Confirm no private sales documents appear in the public repository.
- Add a repository description such as:
  `Python desktop, automation, and offline business software portfolio.`
