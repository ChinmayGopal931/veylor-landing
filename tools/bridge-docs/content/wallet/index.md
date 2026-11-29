# Set up your wallet

Veylor builds on the open-source Vizor Zcash wallet. It adds a Railgun wallet and the bridge between them. One recovery phrase restores access to your shielded ZEC and 0zkUSDC. You authorize payments on your device.

## Install Veylor

1. Open the releases page and choose your platform. For a direct download, match the filename and architecture to your device. [Wallet releases](https://veylor.cash/releases/)
2. Check the downloaded file before opening it. Each release lists its SHA-256 checksum and any available build verification commands. [Verify a download](../security/release-verification.md)
3. Create a wallet, or restore an existing Veylor wallet with its recovery phrase. Store a backup of the phrase offline. Anyone with it can spend from both balances.
4. Allow the wallet to sync. Open the asset you want to receive and share the address for that asset and network. [Receive, send and withdraw](transfers.md)

## Your keys and balances

The Zcash wallet holds shielded ZEC. Veylor derives its Railgun wallet from the same seed using BIP-85. Its `0zk` address receives private transfers on Ethereum. A fresh Ethereum authorization key is derived for each wallet swap, so successive swaps use different authorization addresses.

The maker provides the other asset in a swap. The relayer broadcasts the Ethereum actions your wallet authorizes and collects the agreed fee. Neither needs your recovery phrase. Keep it on your device and in your own backup, including when seeking support or working with an agent. [Wallet source](https://github.com/ChinmayGopal931/vizor-fork) · [Wallet privacy policy](https://veylor.cash/privacy/)

## Make your first transfer

To receive a payment, start with **Receive**. To exchange an existing balance between chains, start a **swap**. These actions use different addresses and charge different fees. [Shield and send ZEC](zcash.md) · [Choose a receiving address](transfers.md) · [Make a swap](swaps.md)
