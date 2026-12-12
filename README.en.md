# Shot View Reference

[中文（默认）](README.md) · MIT

Select a labeled native-resolution identity view for the shot. Left/right means the direction the nose points on screen. Connect identity_image to an identity-reference slot, not a continuation anchor. A missing view fails unless front fallback is enabled. No recognition, cropping or super-resolution.

## Install and check

Clone this repository into ComfyUI's `custom_nodes` directory, then restart an idle instance. Look under `shot tools`. From the repository run `python smoke_test.py` with ComfyUI's Python. Tests use synthetic tensors, not production media. No network calls, weights or private project data are included. Released as a production utility, not a claim of invention.
