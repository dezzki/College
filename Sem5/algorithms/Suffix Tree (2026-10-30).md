# Suffix Tree (2026-10-30)

**Course:** AADS (DSC13) · **Due:** 2026-10-30 · **Coursework ID:** 873779214232

## Question

Write a program to implement a suffix tree.

## Notes

No attachment on Classroom. Submission follows the AADS convention: `.cpp` source file plus output screenshots.

## Solution

`Suffix_Tree.cpp` in this folder — builds a compressed trie of all suffixes by inserting them one at a time and splitting edges on partial matches, then searches a pattern by walking the tree. Tested on banana and abababc.
