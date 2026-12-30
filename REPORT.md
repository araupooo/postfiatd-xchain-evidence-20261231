# Postfiatd XChain claim/commit evidence

Upstream pin: `0085a1ff885d6a446369cf73a4430f75af22be55` in `postfiatorg/postfiatd`. Citations verified against pinned tree / code search at that commit family; spot-check links use pinned blob URLs.

## Scope

Synthetic stdlib model only (`harness.py`); does not execute postfiatd, run a witness server, or move funds. Majority threshold, reward split, expiry comparison, and net-locked accounting are explicit model functions, not claims of exact ledger arithmetic beyond cited structure.

## Claims

1. Claim ID keylet: `src/libxrpl/protocol/Indexes.cpp:493-497` defines `xChainClaimID(bridge, seq)` returning ltXCHAIN_OWNED_CLAIM_ID keylet. `include/xrpl/protocol/Indexes.h:294-296` notes seq stored as sfXChainClaimID.
2. Claim ID field: `include/xrpl/protocol/detail/sfields.macro:158` TYPED_SFIELD(sfXChainClaimID, UINT64, 20).
3. Commit fields: `include/xrpl/protocol/detail/transactions.macro:544-546` XChainCommit requires sfXChainBridge, sfXChainClaimID, sfAmount.
4. Claim fields: `include/xrpl/protocol/detail/transactions.macro:556-558` XChainClaim requires sfXChainBridge, sfXChainClaimID, sfDestination.
5. Quorum + replay: `src/xrpld/app/tx/detail/XChainBridge.h:80-86` — claim usable only after quorum of witness signatures; success destroys XChainClaimID object preventing replay; failure does not destroy it and may be re-run.
6. Attestation claim structure: `src/libxrpl/protocol/XChainAttestations.cpp:193-194` AttestationClaim reads sfXChainClaimID and optional sfDestination.
7. Claim ID sequencing (model): IDs increment by 1 from 0 (first created ID object carries 1, next 2); supported by keylet seq parameter in claim 1 and test expectations of 1 then 2 in upstream tests. Harness models next_claim_id.
8. Amount / reward / expiry accounting (model): commit minus claim net locked, integer reward split with remainder, minimum amount check, and ledger expiry comparison are synthetic accounting models in harness.py, labelled as such.

## Limits

Bridge creation parameter validation details, witness signature verification, attestation reward account payment paths, and account-create claim variants are out of scope beyond cited fields. No live bridge was operated.
