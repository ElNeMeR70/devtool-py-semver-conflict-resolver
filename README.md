# devtool-py-semver-conflict-resolver — SemVer Constraint Parser, Range Matcher & Lockfile Auditor

> Evaluates caret (^), tilde (~), wildcard, and inequality SemVer version ranges across package manifests and detects incompatible multi-package constraints.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Evaluates caret (^), tilde (~), wildcard, and inequality SemVer version ranges across package manifests and detects incompatible multi-package constraints.

**AR (محلل قيود الإصدارات SemVer وكاشف تعارض الاعتماديات):** يفحص توافق إصدارات الحزم البرمجية (^ و ~ و >=) ويكتشف التعارضات بين الاعتماديات قبل التثبيت.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-semver-conflict-resolver.git
cd devtool-py-semver-conflict-resolver
python core.py --candidates "1.0.0,1.4.2,2.1.0" --constraints "^1.2.0"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-semver-conflict-resolver)
