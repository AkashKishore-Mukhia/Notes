# asyncio

## what is asynchronous programming ?
Instead waiting for procesess like `API request`, `DB request` `file reading` give cpu other task to execute while the process completes.



| synchronous programming | async programming |
| :--- | :--- |
|![](./80-resources/sync%20programming.svg)|![](./80-resources/async%20programming.svg)|


Note: in the async programming `Event loop` executed the next available coroutine when one coroutine is paused it's execution for a `waiting operation`.

> e.g. A cheif is preparing topings for pizza as the bread is in the oven instead of waiting for the bread to be ready.

## Three main concept of asyncio
**async:** 
async is a keyword used to define a asynchronous function also called a coroutine function.
|  normal function | async function |
| :--- | :--- |
|<pre lang='python'><code>def fetch_data():</br>   print('fetching data...')</code></pre> | <pre lang='python'><code>async def fetch_data():</br>    print('fetching data...')</code></pre> |

> note: calling a asynchronous function returns a `coroutine object` rather than immediatly execution the function.

**coroutine:**
A coroutine is an object representing an asynchronous computation that can be suspended and resumed.

**await:** 
await tell python i need the result of this asynchronous operation. Suspend my current execution until the result is available let the event loop run the ready tasks.

## Flow diagram of async operations

![](./80-resources/asynio%20flow%20diagram.svg)