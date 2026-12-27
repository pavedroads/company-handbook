---
kind: learn
says: Get the command, sign in, and see whether your laptop has what it needs.
owner: platform
look-again: 2027-03-25
needs: [install, pave]
---

# 1. Get ready

You get one program, sign in, and see whether your laptop is ready. It takes about ten minutes, most of it waiting for downloads.

## Get the command

`pave` is one file, for Linux, a Mac and Windows. [Installing](https://github.com/pavedroads/platform-cli/blob/main/docs/install.md) has the lines to type for your laptop. For the pages after this one you also need Git and Node 26.

Your shell says "command not found", or the file does not start? The same page has the line that helps.

The address in an answer of `pave` leads nowhere? Version 1.0.0 still names the one that this site had before. Open [When Pave says no](../no/index.md), and choose your sentence.

You only visit? None of our platforms answers on the internet, so nobody can sign you in. [Play it on your own computer](https://github.com/pavedroads#try-it): there a small program plays the platform.

## Sign in

<!-- try: run -->
```console
$ pave login
```

Your browser opens. Sign in with the account that your team knows. The first time, GitHub asks whether you authorize `pavedroads-sign-in`. It has no right, so all it learns is who you are. Then you make a passkey, which asks for your finger, your face or a PIN. You see your name, your team and how long the sign-in lasts:

<!-- try: shown, because the name and the hour are yours -->
```text
Signed in as Owen Price, engineer in checkout, until 18:00
```

There is no password of ours, so there is none to forget. You sign in once a day.

## Look at your laptop

Fetch a repository of your team, go into it, and ask. This one belongs to Checkout. [The list of our apps](https://pavedroads.github.io/company-handbook/look-up/repositories/#apps) has the ones of your team:

<!-- try: read, because it looks at your own laptop -->
```console
$ git clone https://github.com/pavedroads/product-api-refunds
$ cd product-api-refunds
$ pave doctor
```

It reads what this repository needs, and says what is missing and how to get it. It changes nothing. This handbook has no list of tools to install, because such a list is wrong a month later.

## You are done when

`pave doctor` ends with "This laptop is ready."

- **It names "the way".** Open the way to the platform with the line that it prints, and sign in again.
- **It ends with "Your side is well. The rest is not you."** Go on reading, and try again in ten minutes.
- **It names anything else.** That one is yours to do first.

[Next: build your practice app](2-build.md){ .next }
