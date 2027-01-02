# A .NET take on libfaketime, and flaky tests made to fail on demand
Status: Rejected
Category: Coding Cookbooks
Recorded: 2026-12-31 by the Cookbook Acquisitions Editor. Working description, not a title; names are Stewart's.

## Reason

libfaketime works by intercepting C library calls, which a .NET port cannot reproduce; and a port would have to be GPL 2.

## Software

Port of libfaketime.

## Original and licence

https://github.com/wolfcw/libfaketime (GPL 2.0 by GitHub's licence field: a port is allowed only under the same licence).

## The cookbook

Flaky tests.

## What I checked

Licence field.

## Not checked

A new tool of our own that forces order, clock and port failures: not yet designed, and the reason to look again.
