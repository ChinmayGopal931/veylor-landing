# Networks and availability

Choose the environment for the task. The Veylor wallet can bridge real funds today. Developers and agents can integrate against the public testnet gateway.

| Product | Network | Availability |
| --- | --- | --- |
| Veylor wallet and built-in bridge | Zcash mainnet and Ethereum mainnet, using ZEC and USDC | Capped public beta. Veylor currently uses a single maker. No external audit has been published. [Wallet releases](releases.md) |
| Public bridge API | Zcash testnet and Ethereum Sepolia, using TAZ and tUSD | Available at `https://api-testnet.veylor.cash`. [Testnet quickstart](quickstart.md) |
| Public bridge API | Mainnet | **Coming soon.** |

## Check the testnet deployment

The maker’s discovery response identifies the Zcash network, Ethereum chain, token and swap contract. The relayer’s terms identify the chain and contract for a relayed payout. The quickstart checks both responses against the expected Sepolia deployment before the wallet prepares any payment. [Connect to testnet](quickstart.md#connect-to-testnet)

TAZ and Sepolia tUSD are test assets. A mainnet USDC balance, ZEC balance or deposit address belongs to a different network.
