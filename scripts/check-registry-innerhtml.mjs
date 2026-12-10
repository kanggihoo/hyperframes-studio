#!/usr/bin/env node
/**
 * Adapted from heygen-com/hyperframes scripts/check-registry-innerhtml.mjs (Apache-2.0).
 *
 * Registry files that read composition variables must set text with `textContent`
 * or build DOM nodes with `createElement`, instead of writing markup via
 * `innerHTML`, `outerHTML`, `insertAdjacentHTML`, or `document.write`.
 */
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");

export const MARKUP_WRITE_BASELINE = new Map();

const READS_VARIABLES = /\bgetVariables\b|\b__hfVariables\b/;
const MARKUP_WRITE =
  /\.(?:inner|outer)HTML\s*\+?=(?!=)|\binsertAdjacentHTML\s*\(|\bdocument\.write(?:ln)?\s*\(/g;
const SOURCE_FILE = /\.(?:html|js|mjs)$/;

/** How many markup writes `source` makes, or 0 when it reads no variables. */
export function markupWrites(source) {
  if (!READS_VARIABLES.test(source)) return 0;
  return source.match(MARKUP_WRITE)?.length ?? 0;
}

/** Files whose markup writes exceed their baseline (0 for a file not listed), sorted by path. */
export function findMarkupWriteGrowth(counts, baseline = MARKUP_WRITE_BASELINE) {
  return [...counts]
    .filter(([path, count]) => count > (baseline.get(path) ?? 0))
    .map(([path, count]) => ({ path, count, allowed: baseline.get(path) ?? 0 }))
    .sort((a, b) => a.path.localeCompare(b.path));
}

export function registrySourceFiles(cwd = repoRoot) {
  const result = spawnSync("git", ["ls-files", "-z", "registry"], { cwd, encoding: "utf8" });
  if (result.error) throw result.error;
  if (result.status !== 0) {
    throw new Error(result.stderr.trim() || `git ls-files exited with status ${result.status}`);
  }
  return result.stdout
    .split("\0")
    .filter((path) => SOURCE_FILE.test(path) && !path.includes(".test."));
}

export function checkRegistryMarkupWrites(cwd = repoRoot) {
  const counts = new Map(
    registrySourceFiles(cwd).map((path) => [
      path,
      markupWrites(readFileSync(join(cwd, path), "utf8")),
    ]),
  );
  return findMarkupWriteGrowth(counts);
}

function main() {
  const grown = checkRegistryMarkupWrites(repoRoot);
  if (grown.length === 0) {
    console.log("Registry markup-write check passed.");
    return;
  }
  console.error(
    "Registry files that read variables write more markup than scripts/check-registry-innerhtml.mjs allows:",
  );
  for (const { path, count, allowed } of grown)
    console.error(`- ${path}: ${count} (allowed ${allowed})`);
  console.error(
    "Set variable text with textContent, or build elements with createElement, instead of innerHTML.",
  );
  process.exitCode = 1;
}

const entryPath = process.argv[1] ? resolve(process.argv[1]) : null;
if (entryPath === fileURLToPath(import.meta.url)) main();
