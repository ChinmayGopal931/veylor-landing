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

**In the testnet CLI**, resume an interrupted forward swap with the same directory, network and original `swap` command. First check that a deposit was recorded and the saved run is unfinished. After a run has finished, `swap` starts another one. [Forward swap command](../quickstart.md#run-a-shielded-swap)

```bash
jq -e '.finished == false and .deposit != null' "$ZECSWAP_CLI_DIR/swap.json"
```

If this prints `true`, the original command follows the saved swap. After a maker refund it sweeps the TAZ back and waits for the sweep to be mined. Use `"$cli" --network testnet status` to sync and check the wallet’s TAZ balance. If the maker cancelled before you deposited, there is no deposit to sweep.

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

Use the original round-trip checkout, environment and `ZECSWAP_CLI_DIR`. Stop any running `settle` process before requesting a refund. Inspect the saved swap and its Sepolia escrow first. [Round-trip CLI setup](https://github.com/ChinmayGopal931/zecSwap/tree/2d88c3ca9f1bbc9188e3e94bf8c055434ad37caa/examples/testnet-roundtrip)

```bash
"$REVERSE_BIN" status
```

If the escrow is unreadable, check the saved funding transaction before retrying anything. For **Claimed**, use `"$REVERSE_BIN" settle` to finish the TAZ sweep. For an eligible refund, the command below caps the relayer fee at **0.1 tUSD** (100,000 base units).

```bash
"$REVERSE_BIN" --max-refund-fee 100000 refund
```

After the request, run `status` again. If the stage is **Refunded** but the payout is still pending, rerun the same `refund` command. It requests the outstanding payout and returns immediately if the contract already paid. Check the Railgun receipt and spendable balance separately.

```bash
node examples/testnet-roundtrip/fund.cjs balance
```

## Resume after an interruption

A timed-out request may still confirm. Keep the original swap record and check both chains before repeating a payment. If a forward claim already settled, resume its pending payout. A failed shielding step can be retried without another swap deposit.
