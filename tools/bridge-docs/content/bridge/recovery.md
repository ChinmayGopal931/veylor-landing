# Deadlines and refunds

Reopen the existing swap in the wallet that started it. Ethereum block time determines who can act. **`t0`** is the deadline for marking the escrow ready. **`t1`** ends the ordinary claim window. The quote and the deadline to fund a reverse escrow can expire earlier.

## If you sent ZEC

Only the maker can cancel or refund the forward escrow. When it does, it reveals the key share your wallet needs to recover the ZEC. Keep Veylor open and unlocked until the transfer back to your wallet confirms. The Zcash transaction fee comes out of the deposit. Any opening fee stays with the maker. [Prices and fees](fees.md)

| While the escrow is unsettled | Who can act |
| --- | --- |
| Before `t0` | The maker can cancel an unready swap. Once it marks the swap ready, you can claim USDC. |
| From `t0` until `t1` | You can claim even if the maker went offline before marking the swap ready. |
| From `t1` until the refund window ends | Only the maker can refund. This window lasts 24 hours on mainnet and one hour on Sepolia. |
| After the refund window | If the maker never refunded, you can claim again. |

**In the testnet CLI**, stop any other swap process using the wallet, then open `swap.json` in the original wallet directory in a local text editor. Leave its contents private and unedited. Resume a deposited swap only when `finished` is `false` and `deposit` contains the recorded transaction ID bytes. A completed run starts a new swap if you run `swap` again.

To resume, use the original checkout, network settings, wallet directory and forward command. The CLI follows the existing escrow and sweeps the TAZ back after a maker refund. Use `./target/debug/zecswap-cli --network testnet status` to sync and check the wallet balance. [Testnet settings](../quickstart.md#connect-to-testnet) · [Forward swap command](../quickstart.md#run-a-shielded-swap)

## If you sent 0zkUSDC

On the swap’s progress screen, **Cancel bridge** is available before payment. For a funded swap, choose **Request refund** when available, confirm, and keep Veylor open and unlocked. The escrow stage determines the outcome.

| Escrow stage | What you can do |
| --- | --- |
| **Open** | Request a refund while the escrow is unready. If you already signed a settlement approval, wait until it lands or can no longer land, then check the stage again. |
| **Ready** | The maker may claim before `t1`. From `t1` onward, you can refund the unclaimed escrow. |
| **Claimed** | Finish receiving the ZEC. The maker’s claim has settled the swap. |
| **Refunded** | The escrow refund has settled. A separate payout shields USDC into your committed Railgun note, less the relayer and shielding fees. Screening can delay spendability. |

If Railgun returns the payout to the swap’s vault, open **View refunds** and choose **Recover refund** when available. [Railgun screening](../concepts/screening.md)

### Refund a testnet return swap

For both public tUSD and 0zkUSDC funding, a refund goes to the Railgun wallet derived from the original CLI seed.

From the original checkout, restore the same testnet settings, wallet directory and Railgun scan settings. Stop any running `settle` process before requesting a refund. Check the on-chain stage and deadlines locally. Keep wallet state files and signed refund requests out of support messages. [Testnet settings](../quickstart.md#connect-to-testnet) · [Pinned return client setup](https://github.com/ChinmayGopal931/zecSwap/tree/5cfa7de7828005711dec2bdb127ab1e9fa819bb3/examples/testnet-roundtrip)

```bash title="Check the reverse escrow"
./target/debug/veylor-reverse status
```

If the escrow is unreadable, check the saved funding transaction before retrying anything. For **Claimed**, use `./target/debug/veylor-reverse settle` to finish the TAZ sweep. For an eligible refund, the command below caps the relayer fee at **0.1 tUSD** (100,000 base units).

```bash title="Request a refund"
./target/debug/veylor-reverse --max-refund-fee 100000 refund
```

After the request, run `status` again. If the stage is **Refunded** but the payout is still pending, rerun the same `refund` command. It requests the outstanding payout and returns immediately if the contract already paid. Check the Railgun receipt and spendable balance separately.

```bash title="Check the Railgun balance"
node examples/testnet-roundtrip/fund.cjs balance
```

## Resume after an interruption

A timed-out request may still confirm. Keep the original swap record and check both chains before repeating a payment. If a forward claim already settled, resume its pending payout. A failed shielding step can be retried without another swap deposit.
