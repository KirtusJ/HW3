# Last Light

A fictional ferry timetable running inside Tailorbird OS 2.0. Robin matches routes and computes sailing times in Canary. Wren serves HTTP/1.1 in Humboldt. Sign in, choose an arrival time and save a crossing for the current session.

[Download the runnable ZIP](Last-Light.zip) · [Watch the browser demo](Last-Light.mp4) · [Read the review](app/Last-Light-ACR.md) · [Browse the source](app/src/)

![Last Light sign-in screen](app/screens/Sign-in.png)

## Run locally

Use Linux x86-64 with QEMU system x86-64 and the OVMF 4 MiB firmware pair. From this folder, extract into a new directory and start the disposable guest.

```sh
unzip Last-Light.zip -d run
cd run/Last-Light
sh play.sh
```

Open [Last Light](http://127.0.0.1:18089/) once the guest is ready. Sign in as **mira** or **kai** with the public demo PIN **0620**. Use fictional data only. Ctrl+C stops the guest.

Try arriving at 09:07, then choose **After hours** and save tomorrow’s ferry. The footer shows the guest connection and request count.

## Reproduce the review

The [app directory](app/) contains the extracted project except for the two boot images, which are compressed in the ZIP. Use the extracted ZIP for the [full replay instructions](app/README.md). The [Lattice history](app/lattice/) and [client traces](app/evidence/) cover the original side-by-side comparison and the single-listener login build.

The service is a local experiment. Its demo sessions are held in memory and clear when the guest stops.

ZIP SHA-256 `efab0fd2b933decd5aebbf86d095b224f6e260f4248b19bb47be0d2ed9fd73a0`
