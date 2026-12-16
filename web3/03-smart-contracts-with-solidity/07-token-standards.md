---
id: 7914f9f3-ff9d-41f8-8710-586a2b17d1c2
---

# Token Standards

**A token standard is an agreed list of functions and events a token contract must expose, so wallets and exchanges can work with it without special code.**

## Before you start
<!-- bite: f93bfdd6-db46-4af4-8d77-e725c9348661 -->

You should have MamaTill v5 from [[web3/03-smart-contracts-with-solidity/06-inheritance-and-libraries|06 — Inheritance and Libraries]], with roles inherited and slots unmoved, and the token shapes from [[web3/01-foundations/07-tokens-coins-and-nfts|foundations/07 — Tokens, Coins and NFTs]] behind them.

After this lesson you will be able to:

1. Name the four ways widely used tokens break the ERC-20 spec, and the integration failure each one causes.
2. Write a deposit that credits the measured balance delta, never the sent amount.
3. Explain the NFT receiver callback and the whole-collection approval as security surfaces, not conveniences.
4. State the ERC-4626 rounding directions, and why an unseeded vault is exploitable.

## What a token standard is
<!-- bite: 1f0d0e7b-c4f0-4f42-84be-4e76e33bbc6e -->

A new token can appear in a wallet the day it is made, with no special code on the wallet's side. How? The wallet already speaks a fixed list of functions and messages, and the new contract merely exposes them. An ERC is **a function signature list plus expected events**. There is no registry, no certification and no enforcement — a contract *is* an ERC-20 because it exposes those functions and emits those events, and wallets and exchanges recognise it on that basis.

**Which means a token can be almost-compliant, and almost is where the bugs live.** MamaTill's customers hold till shares — fungible claims on the till's takings — and the till will accept deposits of them. Everything below is about what happens between a deposit being sent and MamaTill believing it arrived.

## Think of it like this
<!-- bite: 11cf85a0-dd37-441b-8558-8acce8ac1091 -->

Think of a standard plug socket. Any appliance with the right pins fits any socket in the world, so a traveller can charge a phone anywhere without carrying a bag of adapters. The socket promises a shape, and the shape is all it promises.

**Where the analogy stops working.** A socket cannot quietly take a cut of the electricity, change its voltage overnight, freeze one traveller's account, or call the appliance back mid-charge to ask it for more. Real tokens do every one of those. Fitting the pins — matching the signatures — says nothing about behaviour, and behaviour is where integrations lose money.

## Where we stopped
<!-- bite: 42088f91-f624-4084-8cf9-39ab6f381a64 -->

`mama-till/MamaTill.sol` holds v5: inherited roles, guarded doors, emitted events, no token handling at all. Customers ask that the till accept till-share deposits and credit the depositors. Step 2 takes that request apart: the deposit shape everyone assumes is wrong for four different real tokens, and the fix is measured deltas plus the safe wrapper.

## Terms used in this lesson
<!-- bite: 8d88c95f-3740-4c6b-95c0-926fddb34a1f -->

1. **Token standard (ERC)**: A numbered interface of function signatures and events. A contract conforms by exposing them; nothing certifies it, and conformance says nothing about behaviour.
2. **SafeERC20**: A wrapper library for token calls that tolerates missing return values, reverts on failure, and zeroes an allowance before replacing it. The correct default for every external token interaction.
3. **Fee-on-transfer**: A token that keeps a cut of every transfer, so the recipient receives less than was sent. Crediting the sent amount overstates every such deposit.
4. **Rebasing**: A token whose balances change without any transfer or event, by a supply adjustment applied to all holders at once. Cached absolute balances silently desynchronise.
5. **Approval race**: Changing a non-zero allowance to another non-zero value lets the spender front-run and spend both amounts. The defence is approving to zero first.
6. **Vault share**: A deposit receipt from a tokenised vault under ERC-4626 — assets in, shares out, shares redeemable for a share of the assets plus yield. Share price is a ratio, so rounding direction decides who keeps the dust.

## Step 1: Signatures, not behaviour
<!-- bite: bde1b65c-e104-4f55-92ae-fdf52b06ac4a -->

Say the quiet part plainly, because every integration bug below grows from it: **"it implements ERC-20" is a claim about function signatures, not about behaviour.** Real tokens return nothing, take fees, rebase, freeze accounts and call you back mid-transfer. The interface is in [[web3/01-foundations/07-tokens-coins-and-nfts|foundations/07]]; what matters here is that widely used tokens violate it, and integrations that assume compliance lose money — roughly half the DeFi exploit surface is integrations that assumed otherwise.

**Done when** you can explain, in one sentence each, what a signature promise cannot guarantee about a token's behaviour.

## Step 2: ERC-20 — and the four ways real tokens break it
<!-- bite: cffeee02-f0b5-4789-a2a1-c6304ee73c5d -->

The fungible-token interface, taken as given: transfers, approvals and balance reads under fixed selectors, with `Transfer` and `Approval` events every wallet watches for. Four widely used tokens already break it, each in a different direction. Taken together they are the reason the safe wrapper exists — the four breaks follow, one per bite.

**Done when** you can name all four breaks before reading their bites.

## Step 2: ERC-20 — and the four ways real tokens break it: break 1, no return value
<!-- bite: 6e7e2ae2-7b16-4775-b70b-e80fef1f7fdd -->

**1. No return value.** The spec says `transfer` returns `bool`. **USDT and BNB return nothing.** A Solidity call expecting a `bool` from a function returning nothing reverts on decode — so naive integrations simply cannot transfer USDT. This is the single most common integration bug in DeFi, and it fails closed: annoying, not exploitable, which is why it survived so long.

**Done when** you can say why expecting a boolean from a silent transfer reverts, and why the failure is merely annoying rather than dangerous.

## Step 2: ERC-20 — and the four ways real tokens break it: break 2, fee on transfer
<!-- bite: ce9c7495-95eb-429d-a8cd-5514952c5e91 -->

**2. Fee-on-transfer.** Some tokens take a cut in `transfer`, so the recipient receives less than was sent. Any contract that assumes the balance grew by the sent amount is wrong. **Measure the actual delta:**

```solidity
uint256 before = token.balanceOf(address(this));
token.safeTransferFrom(msg.sender, address(this), amount);
uint256 received = token.balanceOf(address(this)) - before;   // use THIS, not `amount`
```

For MamaTill's till-share deposits this is the load-bearing line: credit `received`, or the till credits money it never got. Worked example 1 traces the overstatement to the unit.

**Done when** you can write the three-line measured-delta deposit from memory and say which variable gets credited.

## Step 2: ERC-20 — and the four ways real tokens break it: break 3, rebasing
<!-- bite: fc5d7023-f461-4c1e-b2aa-9603b11cd9d3 -->

**3. Rebasing.** Balances change without a `Transfer` event — stETH and AMPL are the standard examples. Any contract caching a balance, or accounting in absolute rather than proportional terms, silently desynchronises: its books say one thing, holders actually have another, and no event announces the gap. There is no wrapper fix for this one; the defence is accounting in shares of a total rather than in cached absolutes, or refusing rebasing assets altogether. Worked example 3 traces a balance moving with nobody notified.

**Done when** you can say why a cached absolute balance cannot survive a rebase, and what accounting shape replaces it.

## Step 2: ERC-20 — and the four ways real tokens break it: break 4, the approve race
<!-- bite: fc9d3517-3db7-4d93-8597-1be7f6d356dc -->

**4. The approve race (and USDT's response).** Changing a non-zero allowance to another non-zero value lets the spender front-run and spend both. **USDT reverts** if you set a non-zero allowance while one is outstanding — so integrations must approve to zero first. `SafeERC20.forceApprove` handles this by construction:

```solidity
using SafeERC20 for IERC20;
token.safeTransfer(to, amount);          // handles missing return values, reverts on failure
token.safeTransferFrom(from, to, amount);
token.forceApprove(spender, amount);     // handles the USDT approve quirk
```

**Use `SafeERC20` for every external token interaction, without exception.** It exists because of exactly the list above. Others worth knowing: tokens with blocklists (USDC and USDT can freeze addresses), tokens with more than $18$ or fewer than $6$ decimals, and ERC-777's transfer hooks, which re-introduce reentrancy into what everyone assumes is a safe operation — the imBTC/Uniswap V1 exploit of April 2020 was exactly this.

**Done when** you can narrate the front-run that spends both allowances, and name the call that prevents it.

## Step 3: ERC-721 — NFTs
<!-- bite: 8bafe061-e081-446f-ae94-3f4f124c9d4b -->

```solidity
function ownerOf(uint256 tokenId) external view returns (address);
function safeTransferFrom(address from, address to, uint256 tokenId) external;
function approve(address to, uint256 tokenId) external;
function setApprovalForAll(address operator, bool approved) external;
function tokenURI(uint256 tokenId) external view returns (string memory);
```

Each token id has one owner, unlike the fungible case. Two shapes in this interface are security surfaces rather than conveniences, and the next bite takes the first.

**Done when** you can say what makes the ERC-721 interface different from ERC-20 in one sentence: identity per token, not quantity.

## Step 3: ERC-721 — NFTs: the callback and the blanket approval
<!-- bite: 68d761ad-6f01-4c27-8c35-8d84118b5f84 -->

**`safeTransferFrom` calls `onERC721Received` on the recipient if it is a contract** — a callback intended to prevent tokens being sent to contracts that cannot handle them. It is also **a reentrancy vector**: the recipient gets control mid-transfer, before your function has finished. Multiple NFT mints have been exploited by re-entering through this callback to bypass a per-wallet limit. **Guard it, and apply Checks-Effects-Interactions** → [[web3/04-smart-contract-security/02-reentrancy|reentrancy]].

**`setApprovalForAll` grants control over your entire collection**, to one operator, indefinitely. Marketplace phishing overwhelmingly targets this signature rather than individual approvals, because one signature takes everything.

**Done when** you can state both hazards — mid-transfer control, blanket control — and the guard each one demands.

## Step 4: ERC-1155 — multi-token
<!-- bite: ae412cfb-31ec-4fb2-86a4-90f55229cdb9 -->

One contract, many token ids, each fungible or not. `balanceOf(account, id)`, plus batch operations:

```solidity
function safeBatchTransferFrom(address from, address to,
                               uint256[] calldata ids,
                               uint256[] calldata amounts,
                               bytes calldata data) external;
```

**Batching is the point** — transferring $50$ game items costs far less than $50$ ERC-721 transfers. Standard for games and editioned collectibles. Same `onERC1155Received` callback, same reentrancy consideration: the recipient is called back mid-batch, so the guard from Step 3 travels with it.

**Done when** you can say what one ERC-1155 contract replaces, and which Step 3 hazard it inherits.

## Step 5: ERC-4626 — tokenised vaults
<!-- bite: 135cec13-dcad-4497-9e90-1d420ea98932 -->

A standard interface for deposit an asset, receive shares that accrue yield:

```solidity
function deposit(uint256 assets, address receiver) external returns (uint256 shares);
function redeem(uint256 shares, address owner, address receiver) external returns (uint256 assets);
function convertToShares(uint256 assets) external view returns (uint256);
function totalAssets() external view returns (uint256);
```

It exists because every yield protocol had reimplemented share accounting, and **many had done it wrong in the same way** — the **inflation / donation attack**, where the first depositor donates assets directly to an empty vault to skew the share price and steal subsequent depositors' funds through rounding.

**The standard doesn't fix that by itself.** The mitigations are seeding the vault with a small initial deposit at deployment, or the standard library's **virtual shares and assets** offset. A vault doing neither is exploitable, and this has happened repeatedly in production → [[web3/04-smart-contract-security/04-arithmetic-and-rounding|rounding]].

**Done when** you can narrate the donation attack in three steps, and name both mitigations.

## Step 5: ERC-4626 — tokenised vaults: rounding direction
<!-- bite: 60821781-fd03-4485-b0dd-b333e72e2106 -->

**Rounding direction is normatively specified**: deposits round shares *down*, withdrawals round assets *down*. **Always round in the protocol's favour** — every "off by one wei" exploit is a rounding direction chosen in the user's favour, compounded a million times. Worked example 4 computes both directions on small numbers.

**Done when** you can state both directions without looking, and why the protocol — never the caller — keeps the dust.

## Step 6: Others worth knowing
<!-- bite: 4402e8c1-7bc0-4ef3-98df-cb535241fbcc -->

- **ERC-2612 `permit`** — approve by signature. Removes the separate approval transaction, and is why one-click swaps are possible. Note it uses [[web3/06-building-dapps/02-wallets-and-connection|EIP-712 typed signatures]]
- **ERC-2981** — a royalty *info* interface. Advisory only; marketplaces choose whether to honour it, and most stopped
- **ERC-165** — interface detection: `supportsInterface(bytes4)`. How a contract asks another what it implements

In code, the ERC-165 check for the vault interface computes selector `01ffc9a7` for `supportsInterface(bytes4)` — computed by Keccak-256 in this course's diagram script, not executed on a chain.

**Done when** you can say what each of the three adds, and which one is advisory only.

## Worked example 1: a till-share deposit, measured
<!-- bite: 12c687a8-a247-4166-81d8-07f606321d38 -->

Modelled trace over Python dicts standing in for balances — computed, not a transfer on any chain. MamaTill's balance before: $1000$. A customer deposits $250$ till shares, and the share token keeps a fee of $25$ in transfer.

1. Naive crediting adds the sent amount: $1000 + 250 = 1250$ believed, $1225$ actual — one subtraction: $1250 - 1225 = 25$ of credit backed by nothing.
2. Measured crediting reads the delta: $(1000 + 250 - 25) - 1000 = 225$ received. The customer is credited $225$, the till's books match its holdings, and the fee is visible rather than stolen.

Same deposit, two credits, difference exactly the fee. Step 2's three lines are the whole defence.

## Seeing the interface and its breaks
<!-- bite: 902473ff-920a-477a-8cb0-1adc78f5ae97 -->

One interface, four breaks, one answer — modelled as dict traces for this lesson, with the measured deposit numbers from worked example 1.

![ERC-20 interface and its four spec breaks modelled in Python for this lesson: no return value, a fee taken in transfer leaving 225 received from 250 sent, balances rebasing from 1000 to 1100 without an event, and the approve race spending 100 then 100 again, each answered by SafeERC20 with measured deltas](images/sol-token-breaks.svg)

## Worked example 2: spending both allowances
<!-- bite: fed31423-7a10-4f96-b2e6-3bfba95f274e -->

Modelled trace of break 4, one step at a time:

1. Allowance stands at $100$. The owner signs a change to a new allowance of $100$ for the same spender.
2. A watcher front-runs the change and spends the standing $100$ first. The change now lands, setting a fresh $100$.
3. The spender spends that too: $100 + 100 = 200$ taken against an owner who only ever intended to allow $100$ at a time.

Against USDT the second step reverts instead: approving a non-zero amount while $100$ stands is refused, so the owner must approve $0$ first — which is exactly what `forceApprove` does under the hood.

## Worked example 3: a balance that moved silently
<!-- bite: 54b3c284-7970-49d3-a0d5-74436d35e20e -->

Modelled trace of break 3:

1. A holder's cached balance in an integrating contract reads $1000$. No event is pending; nothing has happened yet.
2. The token rebases upward by a tenth. The holder's true balance is now $1100$; the integrating contract's books still say $1000$, and its event list for the change is empty.
3. Anything priced off the cached $1000$ — collateral value, share counts, payout weights — is wrong by the full gap until some other path refreshes it.

No transfer failed and no rule was broken by the token. The integrator's assumption — balances only move by transfers it can see — was the bug.

## Worked example 4: rounding in the protocol's favour
<!-- bite: ba7a67e4-f3a9-479e-88ae-a7e80baed49c -->

Modelled vault arithmetic, computed in the diagram script. Vault holdings: $3$ assets against $2$ shares outstanding.

1. Deposit $2$ assets. Fair shares: $2 \times 2 / 3$, which is $1.33$ recurring — one multiplication, one division. Rounded down as specified: $1$ share issued.
2. Redeem $1$ share against the same $3$ assets and $2$ shares: $1 \times 3 / 2 = 1.5$, rounded down: $1$ asset returned.
3. The dust — $0.33$ of a share, $0.5$ of an asset — stays in the vault at every step. Reverse either direction and the dust leaks to the caller instead, once per call, forever.

The deposit entry point's selector, for orientation: `deposit(uint256,address)` hashes to a value beginning `6e553f65`, computed the same way.

## The Solidity in this lesson
<!-- bite: d4e7719e-b016-4c14-868b-16ee846b6157 -->

1. **Measured delta**: read balance, transfer, read again, credit the difference — `received`, never the sent `amount`.
2. **`SafeERC20`**: `safeTransfer`, `safeTransferFrom`, `forceApprove` — tolerates silent returns, reverts on failure, zeroes before replacing an allowance.
3. **Receiver callbacks**: `onERC721Received` and its multi-token sibling call the recipient mid-transfer; guard them like any entry point.
4. **Blanket approval**: `setApprovalForAll` hands one operator the whole collection indefinitely — the phishing target of choice.
5. **Vault rounding**: deposits round shares down, withdrawals round assets down; seed or virtually offset an empty vault, or it invites the donation attack.

## Common pitfalls and traps
<!-- bite: 8e9523f6-b33f-4bc0-848e-ac76b92e58a7 -->

1. **Assuming the sent amount arrived.** Fee-on-transfer tokens make the till credit money it never received.
2. **Decoding a boolean from silence.** USDT returns nothing; naive calls revert on decode and the integration simply cannot move the token.
3. **Caching absolute balances of a rebasing token.** The book and the holding part company with no event to warn you.
4. **Approving over a standing allowance.** Front-running spends both amounts; approve zero first, or use `forceApprove`.
5. **Leaving the receiver callback unguarded.** Mid-transfer control is reentrancy with a polite name.
6. **Treating `setApprovalForAll` as routine.** One signature, whole collection, indefinitely — phishing targets exactly this.
7. **Shipping an unseeded vault with friendly rounding.** The donation attack and dust leaks are both one-line defaults away.

## Check your understanding
<!-- bite: 2cee4211-2526-4fad-a366-efc7e2ed8279 -->

Try each one before you open the answer.

1. <!-- q: mcq id="9d7effb2" -->
   A Solidity call expects `bool` from a token whose `transfer` returns nothing. What happens?
   - [x] The call reverts on decode — the integration cannot transfer that token naively
   - [ ] The call succeeds and treats silence as `true`
   - [ ] The call succeeds and treats silence as `false`

   <details><summary>Answer</summary>

   It reverts. There is no boolean in the return data to decode, which is why silent-return tokens need the safe wrapper that checks success without demanding a value.

   </details>

2. <!-- q: exact id="839bb6c7" answer="225" -->
   MamaTill holds $1000$. A customer sends $250$ of a fee-taking token; the fee is $25$. Type the measured deposit MamaTill may credit.

   <details><summary>Answer</summary>

   $225$. $(1000 + 250 - 25) - 1000 = 225$. Crediting $250$ overstates the deposit by exactly the fee.

   </details>

3. <!-- q: gap id="e220328b" answers="measured" -->
   A safe deposit credits the ___ balance delta, never the sent amount.

   <details><summary>Answer</summary>

   Measured. Reading the balance before and after is the entire defence against fee-on-transfer tokens.

   </details>

4. <!-- q: mcq id="1488aed1" -->
   Which ERC-4626 direction keeps the dust inside the protocol on withdrawal?
   - [ ] Round assets up in the withdrawer's favour
   - [x] Round assets down — the protocol keeps the remainder
   - [ ] Round either way; the amounts are too small to matter

   <details><summary>Answer</summary>

   Down. Deposits round shares down and withdrawals round assets down; both spec directions favour the vault, and the reverse leaks value on every call.

   </details>

5. <!-- q: open id="f8d00bcd" -->
   Why does marketplace phishing target `setApprovalForAll` rather than per-token `approve`?

   <details><summary>Answer</summary>

   Model answer: one blanket approval hands an operator the whole collection indefinitely, present and future tokens included. Per-token approval would need a fresh signature per asset, so a single phished signature takes everything under the blanket form.

   </details>

6. <!-- q: open id="877545d0" -->
   A token freezes a customer's address after MamaTill has credited them. Name the design consequence this forces on integrations, beyond the four breaks.

   <details><summary>Answer</summary>

   Model answer: credited balances can become unmovable through no fault of the till, so integrations must treat token behaviour as adversarial and keep accounting that survives per-account freezes — measured deltas on the way in do not help on the way out, which is why token choice itself is a risk decision.

   </details>

## Check your understanding: worked problems
<!-- bite: 96f25f83-6603-4114-b04f-f17c254597cd -->

1. <!-- q: exact id="5e617e11" answer="360" -->
   A deposit sends $400$ of a token charging a $40$ fee. Type the measured amount received.

   <details><summary>Answer</summary>

   $360$. $400 - 40 = 360$: credit the delta, not the sent $400$.

   </details>

2. <!-- q: exact id="cfc99a46" answer="100" -->
   A spender holds a standing allowance of $50$. The owner changes it to a further $50$, and the spender front-runs and spends both. Type the total spent.

   <details><summary>Answer</summary>

   $100$. $50 + 50 = 100$ — double the amount the owner intended to have outstanding at once.

   </details>

3. <!-- q: exact id="3c2625a5" answer="550" -->
   A rebasing balance stands at $500$ in an integrator's cache. The token rebases every holder up by a tenth, with no event. Type the holder's true balance afterwards.

   <details><summary>Answer</summary>

   $550$. $500 + 50 = 550$, while the cache still reads $500$ — the gap is the desync.

   </details>

4. <!-- q: exact id="2b288400" answer="2" -->
   A vault holds $6$ assets against $4$ shares. A deposit of $4$ assets mints shares at fair value rounded down: shares $= (4 \times 4) / 6$ with integer division. Type the shares minted.

   <details><summary>Answer</summary>

   $2$. $4 \times 4 = 16$; $16 / 6 = 2$ remainder $4$; rounded down, $2$ shares — the remainder stays in the vault.

   </details>

## Practice — independent task
<!-- bite: c8fa75b3-33a9-439a-ae37-8eb3380a98b1 -->

1. Write MamaTill's till-share deposit as a labelled fragment: measured delta, safe wrapper calls, credit line using the measured value. Beside it, write what breaks for each of the four token shapes if the credit line used the sent amount instead.
2. List the three interfaces from Steps 3 to 5 as one-line specs — what a holder gains, what a caller must guard — and mark which Step 3 hazard each one carries or drops.

**Done when** the fragment credits only the measured variable, your four break-lines name a distinct failure each, and the ERC-4626 line states both rounding directions.

## Your project so far
<!-- bite: 214b8866-69ad-4c92-b859-adf2677b8f12 -->

```text
mama-till/
├── MamaTill.sol    ← lesson 06: v5 with inherited owner, pause and guard roles; written, not run
└── TillShare.sol   ← lesson 07: till-share deposit fragment with measured-delta crediting and SafeERC20 calls; written, not run
```

## Tradeoffs, limits and extensions
<!-- bite: 8852bd30-39d8-485d-81aa-686133825c6d -->

**"It implements ERC-20" is a claim about function signatures, not about behaviour.** Real tokens return nothing, take fees, rebase, freeze accounts and call you back mid-transfer. Every safe integration measures actual balance deltas, uses `SafeERC20`, and treats an incoming token contract as adversarial code — because roughly half the DeFi exploit surface is integrations that assumed otherwise. The limits are real: no wrapper fixes rebasing books, only share-of-total accounting or refusal does; no interface check proves behaviour, only fork-testing against the real token shows it; and blanket approvals and receiver callbacks remain surfaces to guard per integration. Measure, wrap, and distrust the token you cannot see inside.

## Before moving on
<!-- bite: 2d7f4c03-e544-4232-8209-5e68ae8722bc -->

MamaTill can now take till-share deposits that survive fee-taking tokens, and the neighbouring standards — unique tokens, multi-tokens, vaults — are mapped with their hazards named. The till itself is still a single immutable deployment. The next question is how to fix deployed logic when a bug appears in code that cannot change.

**Next:** [[web3/03-smart-contracts-with-solidity/08-upgradeability-and-proxies|08 — Upgradeability and Proxies]]. Delegated calls, append-only storage, and why the upgrade key becomes the whole security story.

## Related
<!-- bite: 22472269-64ff-48b4-9a48-b71347f865c3 -->
- [[web3/01-foundations/07-tokens-coins-and-nfts|tokens, coins and NFTs]] — what a token is
- [[web3/04-smart-contract-security/02-reentrancy|reentrancy]] — the callbacks above
- [[web3/07-the-application-layer/01-defi-primitives|DeFi primitives]] — what gets built on these
- [[build-your-own-shit/16-your-own-token-and-wallet|build your own token and wallet]]

## About this lesson
<!-- bite: f5724275-8b12-453b-8d55-1959fd7fda51 -->

- **Written, not run; traces modelled, selectors computed:** no compiler or EVM was available for this batch, so every interface and deposit fragment here is written-not-run. The four spec-break traces and the vault rounding were modelled as Python dicts and integer arithmetic in `scripts/diagrams/solidity_course.py`, asserted there; the interface selectors quoted (`deposit(uint256,address)` beginning `6e553f65`, `supportsInterface(bytes4)` giving `01ffc9a7`) were computed with its pure-Python Keccak-256, computed-not-executed wherever they appear.
- **Level:** Intermediate. ERC-20, 721, 1155 and 4626, the non-compliant tokens that break integrations, and why `SafeERC20` exists.

*Source: [reference] — Aug 2026.*
