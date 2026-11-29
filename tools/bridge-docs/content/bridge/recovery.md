# Deadlines and refunds

Once funded, each swap has two settlement deadlines, measured by Ethereum block time. The transaction that marks a swap ready must land before **`t0`**. The ordinary claim window closes at **`t1`**. The quote can expire earlier. A reverse swap also has a separate deadline for funding the escrow.

## If you sent ZEC

| While the escrow is unsettled | Who can act |
| --- | --- |
| Before `t0` | The maker can cancel an unready swap. Once it marks the swap ready, you can claim the USDC. |
| From `t0` until `t1` | You can claim even if the maker went offline before marking the swap ready. |
| From `t1` through the refund window | Only the maker can refund. This window lasts 24 hours on mainnet and one hour on Sepolia. |
| After the refund window | If the maker never refunded, you can claim again. |

When the maker cancels or refunds, it reveals its share of the joint Zcash spending key. Reopen and unlock Veylor so it can use that share to move the deposited ZEC back to your wallet. You pay the Zcash transaction fee. Any opening fee stays with the maker. [Prices and fees](fees.md)

## If you sent 0zkUSDC

While the escrow is unready, you can request a refund. If you already authorized settlement, the wallet waits until that authorization lands or expires and checks the chain again. This prevents a delayed approval from racing a refund. Passing `t0` alone never gives the maker a claim.

Once the escrow is ready, the maker can claim before `t1`. From `t1` onward, you can refund any unclaimed escrow. The refund reveals your share so the maker can recover ZEC it sent. A separate payout returns USDC to your chosen Railgun note, less applicable fees. [Settlement contract](https://github.com/ChinmayGopal931/zecSwap/blob/2470b7cf535185e837bfe5af5e641ea2c964a23f/contracts/src/ZecSwap.sol#L504-L524)

## Resume after an interruption

Reopen the saved swap in the same wallet and let it check both chains. A transaction can still confirm after a request times out. If settlement succeeded but shielding failed, the wallet can retry the payout. If Railgun returned the tokens to the swap’s vault, you can authorize the wallet to shield them again.
