---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

> From 31 items, 1 important content pieces were selected

---

1. [Home Assistant OS 19.0 brings host-based CLI, smaller images and reproducible builds](#item-1) ⭐️ 7.0/10

---

<a id="item-1"></a>
## [Home Assistant OS 19.0 brings host-based CLI, smaller images and reproducible builds](https://github.com/home-assistant/operating-system/releases/tag/19.0) ⭐️ 7.0/10

Home Assistant OS 19.0 moves the `ha` CLI from a separate container onto the host OS, stops shipping the deprecated multicast plugin on new installations, and compresses the root filesystem with zstd. It is based on Buildroot 2025.02.21, upgrades Docker to v29.10.2, makes OS builds reproducible, and adds support for UFS storage on Generic x86-64 and Realtek RTL8851BU Wi-Fi 6 adapters on all boards. The release recommends that all users update, offering smaller downloads, changes meant to extend eMMC and SD card lifespan, and broader hardware compatibility. Reproducible builds also let anyone verify that an official image matches its published source, while new downstream build options help maintainers of community and custom board ports. The zstd change saves over 40 MiB on Home Assistant Green, and storage wear is reduced by dropping per-line unique metadata from Docker's journald logs and disabling transparent huge pages on Rockchip, Amlogic and generic aarch64 boards. After updating, the Supervisor automatically removes the old CLI container and image, console behavior stays the same, and existing multicast plugin installations keep their current configuration.

github · agners · Dec 30, 21:21

**Background**: Home Assistant OS is an operating system for running the Home Assistant home automation platform, with a component called the Supervisor managing its containers and plugins. It is built with Buildroot, a tool that generates embedded Linux systems through cross-compilation. Reproducible builds are development practices that ensure the same source always yields the same binary, creating an independently verifiable path from source to binary code. Write amplification occurs when flash storage physically writes more data than was requested, which wears out media such as eMMC and SD cards faster.

<details><summary>References</summary>
<ul>
<li><a href="https://buildroot.org/">Buildroot - Making Embedded Linux Easy</a></li>
<li><a href="https://reproducible-builds.org/">Reproducible Builds — a set of software development practices that...</a></li>
<li><a href="https://en.wikipedia.org/wiki/Solid-state_storage">Solid-state storage - Wikipedia</a></li>

</ul>
</details>

**Tags**: `#home-assistant`, `#home-assistant-os`, `#release`, `#hardware-support`, `#docker`

---