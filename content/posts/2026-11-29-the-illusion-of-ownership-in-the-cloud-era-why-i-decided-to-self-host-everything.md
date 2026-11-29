---
Title: 'The Illusion of Ownership in the Cloud Era: Why I Decided to Self-Host Everything'
Date: 2026-11-29 16:43:00
Category: tech
Slug: illusion-of-ownership-selfhost-everything
Summary: Modern cloud services promise convenience but charge our digital sovereignty. Here is why I took back control of my data, network, and publishing by self-hosting my entire setup.
Image: https://files.catbox.moe/6exs4r.jpg
Tags:
  - tech
  - linux
---

There is a quiet difference between *using* a tool and *becoming the product* of the infrastructure it runs on. Over the past fifteen years, personal computing has undergone an almost invisible pendulum swing: we moved from autonomous local machines, where every file lived on a tangible filesystem and every protocol was open, to dumb terminals tethered to a handful of corporate data centers.

They called it convenience. In practice, it was the largest transfer of technical sovereignty in the history of computing.

When your entire digital life—your writing, your backups, your media, your DNS queries, and even how you publish a thought on the web—relies on proprietary APIs and unilateral terms of service, you own nothing. You operate under a revocable grant. One policy change, an automated lockout with no human review, or a service shutdown is all it takes for years of work to vanish behind a `403` or `410 Gone` error.

Reclaiming control through self-hosting is not technological nostalgia. It is a philosophical and technical stance against centralization.

---

## The Problem of Excessive Abstraction

The modern software industry sells the idea that infrastructure should be invisible: "Don't manage servers, don't configure networks, don't compile anything—just click." The side effect of this relentless abstraction is a loss of agency. When everything is a third-party black box, users stop understanding how bits travel, where data rests, and what metadata leaks with every request.

Self-hosting flips that equation. By taking ownership of your own stack, you trade the passivity of a consumer for the intentionality of an operator:

* **Transparency over data flow:** You know exactly which process is listening on which port, where every packet is routed, and what is written to disk.
* **Reduced attack surface and noise:** No built-in telemetry, no third-party tracking scripts, and no bloated interfaces shipping dozens of megabytes of JavaScript just to render plain text.
* **Immunity to planned obsolescence:** Free software, standard protocols (HTTP, S3, SMB, RSS, WireGuard), and open formats (Markdown, SQLite, flat files) do not depend on the financial health of any Silicon Valley startup.

---

## How This Philosophy Translates Into My Architecture

Talking about digital sovereignty only matters when it holds up in daily practice. In my setup, the goal was never to build a complex lab out of vanity, but to engineer a lean, auditable, and resilient infrastructure capable of running 24/7 with minimal power draw:

```text
+-------------------------------------------------------------------+
|  CLIENTS (Gentoo Desktop / Devuan ThinkPad / Mobile)              |
|   ├── DNS Resolution: dnscrypt-proxy (DoH / zero ISP leaks)       |
|   └── Transport: Encrypted private mesh (WireGuard/Tailscale)     |
+---------------------------------+---------------------------------+
                                  |
                                  v (P2P Tunnel - Zero public ports)
+-------------------------------------------------------------------+
|  PRIMARY ARM64 NODE (Raspberry Pi 4 / Docker Engine)              |
|   ├── Storage & Network: Samba (SMB) + Garage (S3-compatible API) |
|   ├── Media & Curation: Jellyfin + Miniflux (Chronological RSS)   |
|   └── Management & Observability: Portainer + host metrics        |
+-------------------------------------------------------------------+

+-------------------------------------------------------------------+
|  WEB PUBLISHING LAYER (This Blog)                                 |
|   Markdown (.md) ──> Git ──> Pelican (Static Build) ──> Edge CDN  |
|   ▲                                                               |
|   └── Edited via Sveltia CMS (/admin) hosted on the same domain   |
+-------------------------------------------------------------------+
```
![raspberrypi4](https://files.catbox.moe/6exs4r.jpg)

Each block in this topology eliminates a specific point of dependency:

* **Dedicated Hardware Compute and Containers:** A dedicated ARM64 node (Raspberry Pi 4) serves as the backbone for continuous services, isolated in Docker containers and managed declaratively. Every service has a clear scope and defined resource limits.
* **Decoupled Storage Without Lock-In:** Instead of locking files and backups into closed clouds, local storage is served internally via SMB shares and exposed through an S3-compatible object layer (using Garage). If I need to migrate data to another server tomorrow, the protocol remains identical.
* **Overlay Networking and End-to-End Encryption:** No administrative ports are exposed directly to the public internet. Communication between machines—whether my desktop running Gentoo Linux, my laptop, or the home server—takes place over an encrypted private mesh via WireGuard/Tailscale, paired with local DNS filtering and *DNS-over-HTTPS* (`dnscrypt-proxy`) to prevent query leaks to conventional ISPs.
* **Algorithm-Free Information Consumption:** Content curation returns to the reader through a self-hosted RSS aggregator (Miniflux) and a personal media server (Jellyfin). No algorithm decides what rises to the top of the screen; the feed is chronological and shaped strictly by the sources I choose to follow.
* **Static, Version-Controlled Publishing:** This very blog rejects heavy dynamic databases and platforms that hijack author identity. Every post starts as plain Markdown, versioned in Git, statically compiled by Pelican, and served at the edge—with a lightweight admin layer (Sveltia CMS) running on the same domain to enable browser-based editing without giving up open formats.

---

## The Real Price of Autonomy

Defending self-hosting requires honesty: **autonomy costs cognitive effort.**

In the commercial cloud, failure is opaque and outsourced; on your own server, failure is explicit and yours. When a daemon crashes after an update, when a firewall rule blocks a container, or when a vulnerability is found in a container image, there is no support ticket to open. You read the logs, trace the error code, understand the cause, and fix it.

Yet that friction is precisely where the real value lives. Every issue diagnosed on your own infrastructure deepens your command over the machine. With each service moved off a corporate server and onto hardware you control, the computer stops being a mere consumption storefront and becomes what it was always meant to be: a direct extension of the operator's intent.

Ultimately, self-hosting everything is not about isolating yourself from the network—it is about participating in it on equal footing, as a sovereign node rather than a dependent terminal.
