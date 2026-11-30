# Networks and availability

The wallet’s built-in bridge runs on mainnet. The public API uses test assets on Zcash testnet and Ethereum Sepolia.

| Product | Network | Availability |
| --- | --- | --- |
| Veylor wallet and built-in bridge | Zcash mainnet and Ethereum mainnet, using ZEC and USDC | Capped public beta. Veylor currently uses a single maker. No external audit has been published. [Wallet releases](releases.md) |
| Public bridge API | Zcash testnet and Ethereum Sepolia, using TAZ and tUSD | Available at `https://api-testnet.veylor.cash`. [Testnet quickstart](quickstart.md) |
| Public bridge API | Mainnet | **Coming soon** at `https://api.veylor.cash`. |

## Bridge contracts

| Ethereum network | Swap contract | Source on Etherscan |
| --- | --- | --- |
| Mainnet | [`0x5c02d1b77993ff53d65fe55e181957f2f9aa2a55`](https://etherscan.io/address/0x5c02d1b77993ff53d65fe55e181957f2f9aa2a55#code) | Verified exact match |
| Sepolia (public testnet API) | [`0x62ce626c5a30528b8ee33145d491785082a6cf8a`](https://sepolia.etherscan.io/address/0x62ce626c5a30528b8ee33145d491785082a6cf8a#code) | Unverified |

The Sepolia address above identifies the **public API** deployment. When building from a source revision, compare the address here with both live services before creating a payment. The bridge repository also describes other deployments. [Check the deployment](quickstart.md#connect-to-testnet) · [Bridge source on GitHub](https://github.com/ChinmayGopal931/zecSwap)

## Tokens and Railgun pools

**0zkUSDC** is a private balance of USDC inside Railgun. It uses the same ERC-20 contract as USDC. On testnet, the bridge uses **tUSD** on Sepolia. Both bridge tokens use six decimal places.

| Network | Bridge token | Railgun |
| --- | --- | --- |
| Ethereum mainnet (chain ID `1`) | USDC · [`0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48`](https://etherscan.io/token/0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48) | [Pool contract](https://etherscan.io/address/0xFA7093CDD9EE6932B4eb2c9e1cde7CE00B1FA4b9) · [USDC held in the pool](https://etherscan.io/token/0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48?a=0xFA7093CDD9EE6932B4eb2c9e1cde7CE00B1FA4b9) |
| Ethereum Sepolia (chain ID `11155111`) | tUSD · [`0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c`](https://sepolia.etherscan.io/token/0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c) | [Pool contract](https://sepolia.etherscan.io/address/0xecfcf3b4ec647c4ca6d49108b311b7a7c9543fea) · [tUSD held in the pool](https://sepolia.etherscan.io/token/0x64c4a5cb09fe0b706d4cf24dc0a45fff275d727c?a=0xecfcf3b4ec647c4ca6d49108b311b7a7c9543fea) |

Circle also issues [Sepolia USDC](https://sepolia.etherscan.io/token/0x1c7D4B196Cb0C7B01d743Fbc6116a902379C7238). Veylor’s public testnet accepts only the tUSD contract above. To fund a wallet, use its receiving address. The explorer links show contract addresses and aggregate pool holdings. [Circle’s USDC contracts](https://developers.circle.com/stablecoins/usdc-contract-addresses) · [Railgun’s deployments](https://docs.railgun.org/wiki/learn/helpful-links) · [Railgun TVL on DefiLlama](https://defillama.com/protocol/railgun)

## Check the testnet deployment

The maker’s discovery response identifies the Zcash network, Ethereum chain, token and swap contract. The relayer’s terms identify the chain and contract for a relayed payout. The quickstart checks both responses against the expected Sepolia deployment before the wallet prepares any payment. [Connect to testnet](quickstart.md#connect-to-testnet)

TAZ and Sepolia tUSD are test assets. A mainnet USDC balance, ZEC balance or deposit address belongs to a different network.
