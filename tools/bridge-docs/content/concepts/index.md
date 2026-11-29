# Shielded ZEC and 0zkUSDC

Your shielded ZEC stays on Zcash. Your shielded USDC stays on Ethereum, in Railgun. Veylor builds on the open-source Vizor Zcash wallet and derives your Railgun wallet from the same Zcash seed. [Keys and recovery](recovery.md) · [Vizor](https://vizor.cash/) · [Veylor wallet source](https://github.com/ChinmayGopal931/vizor-fork)

## ZEC on Zcash

Your Zcash wallet can receive shielded or transparent ZEC. A payment between shielded addresses keeps the sender, recipient and amount private on-chain. If you receive ZEC at a transparent address, you can shield it in Veylor before spending it. [Shield and send ZEC](../wallet/zcash.md)

## USDC and 0zkUSDC on Ethereum

**0zkUSDC** is Veylor’s name for USDC held in Railgun’s shielded pool. Shielding changes who can see your balance. The underlying token is still USDC on Ethereum. [USDC contract and pool balance](../networks.md#tokens-and-railgun-pools) · [How Railgun shielding works](https://docs.railgun.org/wiki/learn/shielding-tokens)

If an exchange is sending you USDC, share the Ethereum `0x` deposit address under **Receive → USDC**. If another Railgun user is paying you privately, share the `0zk` address under **Receive → 0zkUSDC**. [Receive, send and withdraw](../wallet/transfers.md)

## When you need the bridge

Sending ZEC to another Zcash wallet or 0zkUSDC to another Railgun wallet uses just one chain. Use the bridge when you want to exchange shielded ZEC on Zcash for 0zkUSDC on Ethereum, or make the return trip. [Make a swap](../wallet/swaps.md)
