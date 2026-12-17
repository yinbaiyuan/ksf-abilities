import { gunzipSync } from 'node:zlib';
import { isDeepStrictEqual } from 'node:util';

// An entry can retire while its former members remain in other bundles.
// Keep the original archive byte for byte. Only ignore retired owner labels,
// never member IDs, resources, dependencies, or changes to active owners.
export function onlyRetiredOwners(previous, candidate, entries) {
  if (!Array.isArray(entries) || !entries.length) return false;
  const parse = bytes => JSON.parse(gunzipSync(bytes, {maxOutputLength: 32 * 1024 * 1024}));
  const prior = parse(previous);
  if (prior.protocol !== 'ksf-ability-package-v1') return false;
  let removed = false;
  for (const member of prior.objects) {
    const owners = member.distribution?.owners;
    if (!Array.isArray(owners)) continue;
    member.distribution.owners = owners.filter(id => entries.includes(id));
    if (member.distribution.owners.length !== owners.length) removed = true;
  }
  return removed && isDeepStrictEqual(prior, parse(candidate));
}
