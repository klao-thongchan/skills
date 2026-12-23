---
name: unsloth
description: "Unsloth: 2-5x faster LoRA/QLoRA fine-tuning, less VRAM."
version: 1.0.0
author: Orchestra Research
license: MIT
dependencies: [unsloth, torch, transformers, trl, datasets, peft]
platforms: [linux, macos]
metadata:
  hermes:
    tags: [Fine-Tuning, Unsloth, Fast Training, LoRA, QLoRA, Memory-Efficient, Optimization, Llama, Mistral, Gemma, Qwen]

---

# Unsloth Skill

Assistance with unsloth development, generated from official documentation.

## When to Use This Skill

This skill should be triggered when:
- Working with unsloth
- Asking about unsloth features or APIs
- Implementing unsloth solutions
- Debugging unsloth code
- Learning unsloth best practices

## Quick Reference

### Common Patterns

#### Serving Unsloth Studio to Remote & Mobile Devices
Unsloth Desktop / Studio does not have a native mobile app for iOS or Android. Serve models to mobile devices and remote browsers using its built-in web endpoints:

1. **Out-of-Home / Remote HTTPS Access (Cloudflare Tunnel)**
   ```bash
   unsloth studio --secure -p 8888
   ```
   - In UI: **Settings → Remote & LAN → Remote access → Start**.
   - Remote devices connect via the generated `https://<random>.trycloudflare.com` URL in any mobile browser (Safari/Chrome).
   - Sign in on the remote browser as user `unsloth` with the configured remote/admin password.

2. **Local Area Network (LAN) Access (Same Wi-Fi)**
   ```bash
   unsloth studio -H 0.0.0.0 -p 8888
   ```
   - In UI: **Settings → Remote & LAN → LAN access → Start**.
   - Other devices on the same subnet connect via `http://<machine-ip>:8888`.

#### Operational Rules and Pitfalls
- **Use `--secure` rather than `-H 0.0.0.0 --cloudflare` for internet access**: `--secure` forces a loopback (`127.0.0.1`) bind and fails closed if the tunnel drops, whereas combining wildcard bind with `--cloudflare` leaves a raw, unencrypted HTTP port reachable on the network.
- **Pass `--disable-tools` when opening remote tunnels**: Terminal and Python code execution run as the host user, so an exposed endpoint with enabled tools permits remote code execution.
- **Set a non-default admin password before starting a tunnel**: Unsloth enforces an admin password gate before public exposure; remote web clients authenticate using this password with the username `unsloth`.

## Reference Files

This skill includes full documentation in `references/`:

- **llms-txt.md** - Llms-Txt documentation

Use `view` to read specific reference files when detailed information is needed.

## Working with This Skill

### For Beginners
Start with the getting_started or tutorials reference files for foundational concepts.

### For Specific Features
Use the appropriate category reference file (api, guides, etc.) for detailed information.

### For Code Examples
The quick reference section above contains common patterns extracted from the official docs.

## Resources

### references/
Organized documentation extracted from official sources. These files contain:
- Detailed explanations
- Code examples with language annotations
- Links to original documentation
- Table of contents for quick navigation

### scripts/
Add helper scripts here for common automation tasks.

### assets/
Add templates, boilerplate, or example projects here.

## Notes

- This skill was automatically generated from official documentation
- Reference files preserve the structure and examples from source docs
- Code examples include language detection for better syntax highlighting
- Quick reference patterns are extracted from common usage examples in the docs

## Updating

To refresh this skill with updated documentation:
1. Re-run the scraper with the same configuration
2. The skill will be rebuilt with the latest information

<!-- Trigger re-upload 1763621536 -->



