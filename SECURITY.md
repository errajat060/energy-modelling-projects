# Security

This is a static website and a set of open models. It has no login, no forms that send data, no cookies and no tracking code.

How it is protected:

- Each page has a content security policy. Only the scripts of that page may run.
- Fonts, pictures and data come from the website itself.
- The button "Check this page" compares the open page with the public code on GitHub.
- CodeQL scans the code on every change and once a week, and Dependabot looks for updates every month.
- Every change is tested before it goes live.

If you find a problem, please use the button "Report a vulnerability" in the Security tab if you can see it, or write to me on [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/). Please do not put details of a security problem into a public issue.
