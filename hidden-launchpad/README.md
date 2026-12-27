# Stack Afterdark · Repository breakdown 007

## The Hidden Launchpad

**What can the operator still see?** Pre-Launch Token Access proposes a private route into early token sales. In the contribution service, a wallet address and a contribution amount sit on the same database row. That record matters even if a pool hides links on a public ledger.

[Source snapshot · f442a935](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/README.md) · Reviewed 27 December 2026. This is a static reading of public source. No wallet, keys, deployment or live transaction were used. It is educational commentary, not an audit or an investment recommendation.

### 1. Follow the proposal

The [project brief](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/prd.md#L13-L24) describes contributors putting USDT or USDC into a privacy pool. A project would receive funds and buyers would receive tokens at separate addresses ahead of public launch. The aim is to make it harder for observers to link the wallets.

The [README](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/README.md#L3-L19) goes further, claiming anonymity and fair distribution. Treat both as claims. Even if a pool conceals a link on a public ledger, the application accepting the contribution may keep its own record.

**Ask two questions separately.** What could a public observer learn? What could someone with database access learn?

### 2. Trace one contribution

Follow one field across three files. The [product brief](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/prd.md#L147-L150) lists a project ID, amount and token. The [README example](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/README.md#L212-L223) adds a private key. The route settles the question of whether a caller can leave it out.

- **Interface.** The [contribution dialog](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/components/trading/launchpad-contribute-dialog.tsx#L25-L54) uses a placeholder for signing. The [admin page](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/app/trading/launchpad/admin/page.tsx#L39-L50) does the same. A working form would not by itself verify settlement.
- **Signing.** The [contribution handler](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/app/api/launchpad/contribute/route.ts#L8-L36) marks the private key optional in its input schema. Its next check rejects an absent key. The server then constructs an ethers wallet using the submitted key.
- **Recording.** The [service](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/lib/launchpadService.ts#L95-L107) obtains the signing address and writes it with the project ID, amount, token, transaction hash and allocation. The insert shown here records the address. It does not show the private key being stored.
- **Trust.** A wallet address can link activity. A private key grants signing power. Keep real keys out of this API. Never send anyone your key to reproduce this review. [How Ethereum accounts work](https://ethereum.org/en/developers/docs/accounts/)

### 3. Check what actually moves

A token label in a form tells you what the user selected. It cannot establish which asset moved. The [shielding method](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/lib/launchpadService.ts#L199-L218) parses the amount with six decimals and places it in a transaction’s `value` field. On Ethereum, [transaction value](https://ethereum.org/en/developers/docs/transactions/) is native ETH measured in wei.

The method also sets a short data field. This code alone does not establish a [standard ERC-20 transfer](https://eips.ethereum.org/EIPS/eip-20#methods) of USDT or USDC, a functioning privacy pool or a verified deposit. The receiving contract’s behaviour and asset movements would require separate evidence.

### 4. Follow the allocation through to delivery

In our fictional Cove listing, $100 divided by $0.25 gives 400 tokens. The [status page](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/app/trading/launchpad/status/page.tsx#L33-L59) can display an allocation separately from its status. These figures illustrate the arithmetic only.

The [allocation calculation](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/lib/launchpadService.ts#L220-L227) divides a contribution by the project’s token price using scaled integers. That produces a number the application can record. It does not establish receipt of tokens by a buyer.

The [distribution route](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/app/api/launchpad/distribute/route.ts#L7-L28) also takes a private key for server-side signing. The [service](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/lib/launchpadService.ts#L153-L196) reads pending rows and marks them allocated after the distribution call returns. The [helper](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/lib/launchpadService.ts#L229-L245) does not pass the fetched recipient list or amounts in that call. Whether a contract independently knows the allocations remains unresolved.

### 5. What would change the conclusion?

Look for independent evidence covering the deployed contract and network, stablecoin balance changes, recipient allocations, signing boundaries and who can read retained records. Ask for the privacy model and a review of the actual deployed version. A database status or a transaction hash alone cannot answer all of these questions.

**Source map.** The [dependency list](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/package.json) includes Next.js, TypeScript and ethers.js. The [database helper](https://github.com/mmchougule/pre-launch-access/blob/f442a935aaf4436a57ba547f1b5adf724fdd44a2/lib/db.ts) uses PostgreSQL. The README specifies Ethereum. These sources describe a stack, without establishing a live deployment.

**Bottom line.** An allocation tells you how many tokens are due. Independent evidence must show where the assets went and who can see the records.
