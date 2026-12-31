# Final Axiom import, saved 2026-12-31 17:11 CET

The user approved these 18 wallets and their labels and confirmed during the voice call ending at 16:45 CET on 2026-12-31 that the import into Axiom worked. There are 4 wallets for decu, 9 for cented and 5 for megga, each in that trader's own group.

These files were created after the main backup at 16:29 CET. Restore the main backup first, then copy the folders in here (`exports-2026-12-31/` and `app/`) into `/workspace/wallet-network-tracker`.

- `exports-2026-12-31/`: the exact final import files. Axiom takes the text inside these files pasted into its import box, with "Add to single group" switched off.
- `app/scripts/export-axiom-trading.ts`: the script that created them. Do not rerun it or rebuild the Axiom import unless the user approves.
- `SHA256SUMS`: checksums. Run `sha256sum -c SHA256SUMS` in this folder.

The user stopped the proposed check for duplicate developer wallets already tracked in Axiom, saying it was not a duplicate, and said the import was fully done. No export from the user is needed. The Mac copy was also synced at 16:39 CET (see `inbox/inbox-mac-sync-v3-20261231.md`).
