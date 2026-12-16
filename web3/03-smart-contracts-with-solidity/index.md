# Smart Contracts with Solidity

**Writing programs for the machine in [[web3/02-ethereum-and-the-evm/index|section 02]].** Solidity is a small language pointed at a very strange computer — most of what surprises you is the EVM showing through.

**Read [[web3/04-smart-contract-security/index|section 04]] alongside this one, not after it.** The security material isn't an advanced topic here; it's part of learning the language.

**Conversion status:** **conversion and beast phases complete Dec 2026.** Batches 1–2 revised lessons 01–10 to the teaching standard (MamaTill spine v1→v8, asserted pictures, tagged quizzes with Done-whens: 42,323 words across 01–10 by `wc -w`). The beast phase adds the capstone (lessons 11–13: TillShare v9, proxy upgrade v10, test-suite specification v11 — 52,572 words across 01–13) and the interview bank below; MamaTill reaches v11 as independent assembly. No Solidity compiler exists on the recording machine, so contracts remain written-not-run and labelled as such throughout — selectors, C3 orderings, storage slots, token traces and invariant sequences are computed in Python, gas figures quoted, nothing executed.

## Reading order
1. [[web3/03-smart-contracts-with-solidity/01-what-a-smart-contract-is|what-a-smart-contract-is]] — **[Beginner]** — immutable, public, permissionless, holding money; what contracts genuinely can't do; and why "code is law" was tested once and lost
2. [[web3/03-smart-contracts-with-solidity/02-solidity-fundamentals|solidity-fundamentals]] — **[Intermediate]** — the language, assuming you can already program. Types, globals, errors, visibility, and the 0.8 arithmetic change that made SafeMath obsolete
3. [[web3/03-smart-contracts-with-solidity/03-storage-memory-calldata|storage-memory-calldata]] — **[Intermediate]** — **the reference-vs-copy rule that silently does nothing**, caching storage in loops, memory's quadratic cost, and transient storage
4. [[web3/03-smart-contracts-with-solidity/04-functions-modifiers-visibility|functions-modifiers-visibility]] — **[Intermediate]** — four-byte selectors, what modifiers compile to, `receive`/`fallback`, and why `.transfer()` is deprecated advice
5. [[web3/03-smart-contracts-with-solidity/05-events-and-logs|events-and-logs]] — **[Intermediate]** — the write-only side channel; indexed vs not; the bloom filter and why `eth_getLogs` is slow; reorg safety
6. [[web3/03-smart-contracts-with-solidity/06-inheritance-and-libraries|inheritance-and-libraries]] — **[Intermediate]** — C3 linearisation, what `library` really compiles to, and why inheritance depth is a security property here
7. [[web3/03-smart-contracts-with-solidity/07-token-standards|token-standards]] — **[Intermediate]** — ERC-20/721/1155/4626, **the four ways real tokens break the spec**, and why `SafeERC20` exists
8. [[web3/03-smart-contracts-with-solidity/08-upgradeability-and-proxies|upgradeability-and-proxies]] — **[Advanced]** — `DELEGATECALL`, the three rules you can't break, and the honest argument that **upgradeability converts code-risk into key-risk**
9. [[web3/03-smart-contracts-with-solidity/09-gas-optimisation|gas-optimisation]] — **[Intermediate]** — the wins worth taking, in order, and the ones that trade safety for pennies
10. [[web3/03-smart-contracts-with-solidity/10-testing-and-tooling|testing-and-tooling]] — **[Intermediate]** — Foundry, and **why fuzzing and invariant testing are the baseline here rather than advanced practice**
11. [[web3/03-smart-contracts-with-solidity/11-capstone-1-tillshare-token|capstone-1-tillshare-token]] — **[Intermediate]** — capstone assembly: the TillShare token v9, role inheritance plus measured deposits, ledger modelled with supply conserved
12. [[web3/03-smart-contracts-with-solidity/12-capstone-2-proxy-upgrade|capstone-2-proxy-upgrade]] — **[Advanced]** — capstone walkthrough: the proxy upgrade v10, V1→V2 appended slot by slot, collision modelled, ERC-1967 slot computed
13. [[web3/03-smart-contracts-with-solidity/13-capstone-3-test-suite-specification|capstone-3-test-suite-specification]] — **[Intermediate]** — capstone specification: the v11 test suite — enumerated units, fuzz round trips, solvency and supply invariants, pinned fork

## Interviews
- [[web3/03-smart-contracts-with-solidity/interview/index|Solidity interview bank]] — language and storage, tokens, proxies and gas (21 questions)

## Related
- [[web3/index|web3 curriculum map]]
- [[web3/04-smart-contract-security/index|04-smart-contract-security]] — read in parallel
- [[web3/frameworks/solidity/index|the Solidity toolchain]] — Foundry, Hardhat, OpenZeppelin
- [[web3/frameworks/rust/index|Rust for web3]] — the other major contract language
