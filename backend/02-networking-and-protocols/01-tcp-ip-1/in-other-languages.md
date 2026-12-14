# TCP/IP 1 in Other Languages

> **[Beginner]** · A companion to [[backend/02-networking-and-protocols/01-tcp-ip-1/index|TCP/IP 1: addresses, ports and the handshake]], which writes a plain TCP order server in TypeScript and talks to it with `nc`. Every language here does the same three things — claim a port, wait for the kernel to finish the handshake, then read and write bytes — and what changes is **who owns the socket, and what a read error looks like**.

## Before you start

You can already:

- Say what IP does, what TCP does, and what a port is, and draw the three-way handshake with its sequence numbers → [[backend/02-networking-and-protocols/01-tcp-ip-1/index|the main lesson]].
- Read code in at least one language below. Read §1, §2 and your languages.

After this lesson you will be able to:

1. Open a listening socket and accept one connection in your language.
2. Say which call blocks, which one the kernel has already answered, and who closes the socket.
3. Recognise "connection refused" and "address already in use" in your language's own error type.

## Think of it like this

A hotel front desk: a parcel addressed to the hotel (the IP address) still needs a room number (the port) to reach the right person. The desk clerk — the kernel — takes the call, checks the room exists, and only then puts the caller through to you. Your `accept` call is the clerk handing you a caller who has *already* said hello; the handshake is never your code's job.

**Where the analogy stops working.** A clerk can only hand you one caller at a time and can't be in two conversations at once. A server process can hold thousands of connections, by giving each its own thread, goroutine or task (§1). And a clerk who goes home ends every call; a program that forgets to close its sockets leaks them until the operating system runs out — §2 to §7 show who closes what, and when.

## 1. The same three moves, different names

| Language | Claim the port | Wait for a caller | Read and write |
|---|---|---|---|
| TypeScript — Node | `net.createServer(...)`, `server.listen(4000)` | the callback you passed to `createServer` | `socket.on("data", ...)`, `socket.write(...)` |
| Python | `socket.socket(...).bind(...)`, `.listen(...)` | `listener.accept()` | `conn.recv(...)`, `conn.sendall(...)` |
| Go | `net.Listen("tcp", ":4000")` | `listener.Accept()` | `conn.Read(...)`, `conn.Write(...)` |
| Java | `new ServerSocket(4000)` | `listener.accept()` | `socket.getInputStream()`, `getOutputStream()` |
| Rust | `TcpListener::bind("127.0.0.1:4000")` | `listener.accept()` | `stream.read(...)`, `stream.write_all(...)` |
| C | `socket(...)`, `bind(...)`, `listen(...)` | `accept(...)` | `recv(...)`, `send(...)` |
| C# | `new TcpListener(...)`, `Start()` | `AcceptTcpClient()` | `stream.Read(...)`, `stream.Write(...)` |

Three things are the same everywhere, because the kernel does them: the **three-way handshake finishes before `accept` returns** (SYN, SYN-ACK, ACK — synchronise, synchronise-and-acknowledge, acknowledge), so your code never sends those yourself; **only one program can listen on a port**, so a second server fails at claim time, not at first request; and **port 0 means "kernel, pick a free one"**, which is what the examples below use so they can never collide with your server on 4000.

What genuinely changes is the concurrency and error story: a Python, Java, Rust or C server here blocks a thread per connection (cheap enough for one connection, the point of the exercise); Go hands the connection to a goroutine; C# is shown synchronous because `TcpListener` reads the same either way, while idiomatic C# servers use the `Async` methods so no thread sits blocked. Errors are exceptions in Python, Java and C#, returned error values in Go and Rust, and `-1` plus `errno` in C.

## Terms used in this lesson

1. **Internet Protocol (IP)**: This is the set of rules that moves packets from one computer to another. It finds the computer; it promises neither delivery nor order.
2. **Transmission Control Protocol (TCP)**: This is the set of rules on top of IP that gives two programs a reliable, ordered byte stream. It numbers the bytes, resends lost ones, and puts them back in order.
3. **Port**: This is a number from 0 to 65535 naming one program on a computer. Port 0 is special: claiming it asks the kernel to pick a free port for you.
4. **Socket**: This is your program's end of a connection — in C, literally a small integer (a file descriptor); in the other languages, an object or handle wrapping one.
5. **Listening socket**: This is a socket claimed with a port and left waiting. `accept` takes each finished handshake off its queue and hands you a *new* socket for that caller; the listening socket itself never carries data.
6. **Handshake**: This is the three messages — SYN, SYN-ACK, ACK — that open a TCP connection before any data moves. The kernel runs it; your first read or write happens after it.
7. **Connection refused**: This is your client hearing a reset because nothing was listening on that port. Each language reports it in its own type: a `ConnectionRefusedError` in Python, a `ConnectException` in Java, `ECONNREFUSED` in C.

## 2. Python

A socket is a `socket.socket` object. `socket.SOCK_STREAM` says "TCP byte stream" (the alternative, `SOCK_DGRAM`, is the datagram socket of the User Datagram Protocol, UDP, where each send is its own packet and nothing is promised). Calls block: `accept`, `recv` and `sendall` all wait. For one connection, as here, that is fine; a real Python server either puts each connection on its own thread or uses `asyncio.start_server`, which is the same shape with `await reader.read(...)` and `writer.write(...)`. Errors are exceptions — `OSError` and its subclasses such as `ConnectionRefusedError` — and the socket closes itself when the object is collected or leaves a `with` block.

Save as `main.py`, run with `python3 main.py`. It binds port 0, runs the server on a thread, and acts as its own client so it can finish and check the answer:

```python
import socket
import threading

PRICES = {"jollof": 1500, "suya": 2000, "puff": 300}


def answer(line: str) -> str:
    parts = line.strip().split(" ")
    if len(parts) != 3 or parts[0] != "ORDER":
        return "ERROR unknown command"
    if parts[1] not in PRICES:
        return "ERROR unknown dish"
    qty = int(parts[2])
    if qty < 1:
        return "ERROR bad quantity"
    return f"OK {PRICES[parts[1]] * qty}"


def serve_one(listener: socket.socket) -> None:
    conn, _addr = listener.accept()  # the handshake is already done by the kernel
    with conn:
        data = conn.recv(1024)  # naive, as in the main lesson: one chunk, one line
        conn.sendall((answer(data.decode("utf-8")) + "\n").encode("utf-8"))


def main() -> None:
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))  # port 0: the kernel picks a free port
    listener.listen(5)
    port = listener.getsockname()[1]

    thread = threading.Thread(target=serve_one, args=(listener,), daemon=True)
    thread.start()

    with socket.create_connection(("127.0.0.1", port)) as client:
        client.sendall(b"ORDER suya 3\n")
        reply = client.makefile("rb").readline().decode("utf-8").strip()
    thread.join(timeout=2)
    listener.close()

    assert reply == "OK 6000", reply
    print(reply)
    print("ok: one order answered over a TCP connection")


if __name__ == "__main__":
    main()
```

```text
OK 6000
ok: one order answered over a TCP connection
```

**Verified here:** `python3 main.py` — checked with Python 3.14.10. Sending to a port with nothing listening raises `ConnectionRefusedError`, which is this language's "connection refused" from the main lesson's experiments.

## 3. Go

`net.Listen` does the `socket`, `bind` and `listen` calls in one step and returns a `net.Listener`; `Accept` blocks and returns a `net.Conn`. The idiomatic shape is `go serveOne(listener)` per connection — a goroutine costs a few kilobytes, so Go servers happily block thousands of them. There are no exceptions: every call returns an `error` value you must look at, which is why the example checks `err` after each step instead of wrapping the whole thing in a catch. The bytes are a plain `[]byte`; Go does not decode them for you, so `string(buf[:n])` is an explicit choice, and slicing beyond `n` would read stale bytes from the buffer.

Save as `main.go`, run with `go run main.go`:

```go
package main

import (
	"fmt"
	"log"
	"net"
	"strconv"
	"strings"
)

var prices = map[string]int{"jollof": 1500, "suya": 2000, "puff": 300}

func answer(line string) string {
	parts := strings.Fields(line)
	if len(parts) != 3 || parts[0] != "ORDER" {
		return "ERROR unknown command"
	}
	price, ok := prices[parts[1]]
	if !ok {
		return "ERROR unknown dish"
	}
	qty, err := strconv.Atoi(parts[2])
	if err != nil || qty < 1 {
		return "ERROR bad quantity"
	}
	return fmt.Sprintf("OK %d", price*qty)
}

func serveOne(listener net.Listener) {
	conn, err := listener.Accept() // the handshake is already done by the kernel
	if err != nil {
		return
	}
	defer conn.Close()
	buf := make([]byte, 1024)
	n, err := conn.Read(buf) // naive, as in the main lesson: one chunk, one line
	if err != nil {
		return
	}
	fmt.Fprintf(conn, "%s\n", answer(string(buf[:n])))
}

func main() {
	listener, err := net.Listen("tcp", "127.0.0.1:0") // port 0: the kernel picks a free port
	if err != nil {
		log.Fatal(err)
	}
	defer listener.Close()
	go serveOne(listener)

	conn, err := net.Dial("tcp", listener.Addr().String())
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()
	fmt.Fprint(conn, "ORDER suya 3\n")

	buf := make([]byte, 1024)
	n, err := conn.Read(buf)
	if err != nil {
		log.Fatal(err)
	}
	reply := strings.TrimSpace(string(buf[:n]))
	if reply != "OK 6000" {
		log.Fatalf("reply = %q, want OK 6000", reply)
	}
	fmt.Println(reply)
	fmt.Println("ok: one order answered over a TCP connection")
}
```

```text
OK 6000
ok: one order answered over a TCP connection
```

**Verified here:** `go run main.go` — checked with Go 1.26 (`go version` reports go1.26.10). Go's error for a refused connection is a wrapped `*net.OpError` you can inspect with `errors.Is(err, syscall.ECONNREFUSED)` if you ever need to tell the cases apart.

## 4. Java

`ServerSocket` is the listening socket; each `accept` returns a `Socket` whose `InputStream` and `OutputStream` carry raw bytes. Java forces the issue of errors at compile time: `IOException` is a *checked* exception, so `main` declares `throws Exception` and the serving thread catches it — one bad caller must not take the listener down. Blocking reads park a thread per connection; for a real server you would use a thread pool (`Executors.newVirtualThreadPerTaskExecutor()` on Java 21 gives you a virtual thread per connection, cheap enough to block). Closing is explicit, normally with try-with-resources, which is Java's `with` block.

Save as `Tcp1.java`, run with `javac Tcp1.java && java Tcp1`:

```java
import java.io.IOException;
import java.io.InputStream;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.Map;

public final class Tcp1 {
    static final Map<String, Integer> PRICES = Map.of("jollof", 1500, "suya", 2000, "puff", 300);

    static String answer(String line) {
        String[] parts = line.trim().split("\\s+");
        if (parts.length != 3 || !parts[0].equals("ORDER")) return "ERROR unknown command";
        Integer price = PRICES.get(parts[1]);
        if (price == null) return "ERROR unknown dish";
        int qty;
        try {
            qty = Integer.parseInt(parts[2]);
        } catch (NumberFormatException e) {
            return "ERROR bad quantity";
        }
        if (qty < 1) return "ERROR bad quantity";
        return "OK " + price * qty;
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket listener = new ServerSocket(0, 5, InetAddress.getLoopbackAddress())) {
            int port = listener.getLocalPort(); // port 0 asked the kernel for a free port
            Thread server = new Thread(() -> serveOne(listener));
            server.start();

            String reply;
            try (Socket client = new Socket(InetAddress.getLoopbackAddress(), port)) {
                client.getOutputStream().write("ORDER suya 3\n".getBytes(StandardCharsets.UTF_8));
                client.getOutputStream().flush();
                byte[] buf = new byte[1024];
                int n = client.getInputStream().read(buf);
                reply = new String(buf, 0, n, StandardCharsets.UTF_8).trim();
            }
            server.join();
            if (!reply.equals("OK 6000")) throw new AssertionError(reply);
            System.out.println(reply);
            System.out.println("ok: one order answered over a TCP connection");
        }
    }

    static void serveOne(ServerSocket listener) {
        try (Socket conn = listener.accept()) { // the handshake is already done by the kernel
            InputStream in = conn.getInputStream();
            byte[] buf = new byte[1024];
            int n = in.read(buf); // naive, as in the main lesson: one chunk, one line
            if (n < 0) return;
            String reply = answer(new String(buf, 0, n, StandardCharsets.UTF_8));
            conn.getOutputStream().write((reply + "\n").getBytes(StandardCharsets.UTF_8));
            conn.getOutputStream().flush();
        } catch (IOException ignored) {
            // One bad connection must not take the listener down.
        }
    }
}
```

```text
OK 6000
ok: one order answered over a TCP connection
```

**Verified here:** `javac Tcp1.java && java Tcp1` — checked with Java 21.0.13. A refused connection throws `java.net.ConnectException`; a port already in use throws `BindException` when the `ServerSocket` is created.

## 5. Rust

`TcpListener::bind` and `TcpStream` are the standard library's whole TCP story — no external crate needed. `accept` returns the stream only once the kernel's handshake is done, and that stream *owns* the socket: when it goes out of scope it closes, with no garbage collector involved. Failures are `Result` values, so the example uses `expect` (panic loudly — right for a teaching program, wrong for a server) and `let ... else` to refuse bytes it cannot use. Reading is into a byte buffer; turning bytes into text is a deliberate step (`String::from_utf8_lossy` here), because Rust strings must be valid UTF-8.

Save as `main.rs`, run with `rustc main.rs -o main && ./main`:

```rust
use std::io::{Read, Write};
use std::net::{TcpListener, TcpStream};
use std::thread;

fn answer(line: &str) -> String {
    let prices = [("jollof", 1500), ("suya", 2000), ("puff", 300)];
    let parts: Vec<&str> = line.split_whitespace().collect();
    if parts.len() != 3 || parts[0] != "ORDER" {
        return "ERROR unknown command".to_string();
    }
    let Some(&(_, price)) = prices.iter().find(|&&(dish, _)| dish == parts[1]) else {
        return "ERROR unknown dish".to_string();
    };
    match parts[2].parse::<i64>() {
        Ok(qty) if qty >= 1 => format!("OK {}", price * qty),
        _ => "ERROR bad quantity".to_string(),
    }
}

fn serve_one(listener: TcpListener) {
    let Ok((mut conn, _addr)) = listener.accept() else {
        return;
    };
    let mut buf = [0u8; 1024];
    let Ok(n) = conn.read(&mut buf) else { return }; // naive: one chunk, one line
    let reply = answer(&String::from_utf8_lossy(&buf[..n]));
    let _ = writeln!(conn, "{reply}");
}

fn main() {
    let listener = TcpListener::bind("127.0.0.1:0").expect("bind"); // port 0: kernel picks a port
    let addr = listener.local_addr().expect("local addr");
    let server = thread::spawn(move || serve_one(listener));

    let mut client = TcpStream::connect(addr).expect("connect");
    client.write_all(b"ORDER suya 3\n").expect("write");
    let mut buf = [0u8; 1024];
    let n = client.read(&mut buf).expect("read");
    let reply = String::from_utf8_lossy(&buf[..n]).trim().to_string();
    let _ = server.join();

    assert_eq!(reply, "OK 6000");
    println!("{reply}");
    println!("ok: one order answered over a TCP connection");
}
```

```text
OK 6000
ok: one order answered over a TCP connection
```

**Verified here:** `rustc main.rs -o main && ./main` — checked with Rust 1.96.0. A refused connection comes back as an `Err` whose `kind()` is `ConnectionRefused`; an in-use port is `AddrInUse`.

## 6. C

This is the API every other section is wrapping. `socket` returns a file descriptor — a plain `int`. You fill a `sockaddr_in` yourself: `AF_INET` for IPv4, the loopback address in network byte order (`htonl`), the port in network byte order (`htons`) — the byte order is part of the wire rules, so the kernel helpers exist and forgetting them is a classic bug. `bind`, `listen` and `accept` are separate calls, each returning `-1` on failure with the reason in `errno`; nothing is checked for you, and a forgotten `close` leaks the descriptor. The server runs on a `pthread` only because this one program is also its own client; the kernel still completes the handshake into the listen backlog before `accept` is called.

Save as `main.c`, compile and run with `cc -std=c17 -Wall -Wextra -Werror -pthread main.c -o main && ./main`:

```c
#include <arpa/inet.h>
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

static const struct { const char *dish; int price; } PRICES[] = {
    {"jollof", 1500}, {"suya", 2000}, {"puff", 300}
};

static void answer(const char *line, char *out, size_t out_size) {
    char command[16], dish[16];
    int qty;
    if (sscanf(line, "%15s %15s %d", command, dish, &qty) != 3 || strcmp(command, "ORDER") != 0) {
        snprintf(out, out_size, "ERROR unknown command");
        return;
    }
    for (size_t i = 0; i < sizeof PRICES / sizeof PRICES[0]; i++) {
        if (strcmp(dish, PRICES[i].dish) == 0) {
            if (qty < 1) snprintf(out, out_size, "ERROR bad quantity");
            else snprintf(out, out_size, "OK %d", PRICES[i].price * qty);
            return;
        }
    }
    snprintf(out, out_size, "ERROR unknown dish");
}

/* The server thread owns the accepting. The kernel finishes the handshake
 * and queues the connection before accept() returns it. */
static void *serve_one(void *arg) {
    int listener = *(int *)arg;
    int conn = accept(listener, NULL, NULL);
    if (conn < 0) return NULL;
    char buf[1024];
    ssize_t n = recv(conn, buf, sizeof buf - 1, 0); /* naive: one chunk, one line */
    if (n > 0) {
        buf[n] = '\0';
        char out[64];
        answer(buf, out, sizeof out);
        char reply[80];
        snprintf(reply, sizeof reply, "%s\n", out);
        send(conn, reply, strlen(reply), 0);
    }
    close(conn);
    return NULL;
}

int main(void) {
    int listener = socket(AF_INET, SOCK_STREAM, 0);
    if (listener < 0) { perror("socket"); return 1; }
    int yes = 1;
    setsockopt(listener, SOL_SOCKET, SO_REUSEADDR, &yes, sizeof yes);

    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = 0; /* port 0: the kernel picks a free port */
    if (bind(listener, (struct sockaddr *)&addr, sizeof addr) < 0) { perror("bind"); return 1; }
    if (listen(listener, 5) < 0) { perror("listen"); return 1; }
    socklen_t len = sizeof addr;
    getsockname(listener, (struct sockaddr *)&addr, &len);
    int port = ntohs(addr.sin_port);

    pthread_t server;
    if (pthread_create(&server, NULL, serve_one, &listener) != 0) { perror("pthread_create"); return 1; }

    int client = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in target = {0};
    target.sin_family = AF_INET;
    target.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    target.sin_port = htons((unsigned short)port);
    if (connect(client, (struct sockaddr *)&target, sizeof target) < 0) { perror("connect"); return 1; }
    send(client, "ORDER suya 3\n", 13, 0);

    char buf[1024];
    ssize_t n = recv(client, buf, sizeof buf - 1, 0);
    if (n <= 0) { fprintf(stderr, "recv failed\n"); return 1; }
    buf[n] = '\0';
    close(client);
    pthread_join(server, NULL);
    close(listener);

    if (strcmp(buf, "OK 6000\n") != 0) { fprintf(stderr, "reply = %s", buf); return 1; }
    fputs(buf, stdout);
    puts("ok: one order answered over a TCP connection");
    return 0;
}
```

```text
OK 6000
ok: one order answered over a TCP connection
```

**Verified here:** `cc -std=c17 -Wall -Wextra -Werror -pthread main.c -o main && ./main` — checked with GCC 16.2.1. "Address already in use" is `EADDRINUSE` from `bind`; "connection refused" reaches the client as `ECONNREFUSED` from `connect`.

## 7. C#

`TcpListener` and `TcpClient` mirror the Go and Java shapes: `Start`, `AcceptTcpClient`, then a `NetworkStream` carrying bytes you encode and decode yourself (`Encoding.UTF8`). This example uses the synchronous methods so it stays readable next to the others; production ASP.NET Core code uses `AcceptTcpClientAsync` and `ReadAsync`, so a blocked read costs no thread. Errors are exceptions (`IOException`, `SocketException`), and `using` declarations dispose the sockets deterministically — the C# answer to Rust's drop and Python's `with`.

Save as `Program.cs` (any modern .NET project: `dotnet new console`, replace its `Program.cs`, then `dotnet run`):

```csharp
using System;
using System.Collections.Generic;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Text;
using System.Threading;

static class Program
{
    static readonly Dictionary<string, int> Prices = new()
    {
        ["jollof"] = 1500,
        ["suya"] = 2000,
        ["puff"] = 300,
    };

    static string Answer(string line)
    {
        string[] parts = line.Trim().Split(' ');
        if (parts.Length != 3 || parts[0] != "ORDER") return "ERROR unknown command";
        if (!Prices.TryGetValue(parts[1], out int price)) return "ERROR unknown dish";
        if (!int.TryParse(parts[2], out int qty) || qty < 1) return "ERROR bad quantity";
        return $"OK {price * qty}";
    }

    static void ServeOne(TcpListener listener)
    {
        try
        {
            using TcpClient conn = listener.AcceptTcpClient(); // handshake already done
            NetworkStream stream = conn.GetStream();
            byte[] buf = new byte[1024];
            int n = stream.Read(buf, 0, buf.Length); // naive: one chunk, one line
            if (n <= 0) return;
            string reply = Answer(Encoding.UTF8.GetString(buf, 0, n));
            byte[] bytes = Encoding.UTF8.GetBytes(reply + "\n");
            stream.Write(bytes, 0, bytes.Length);
        }
        catch (IOException)
        {
            // One bad connection must not take the listener down.
        }
    }

    static void Main()
    {
        var listener = new TcpListener(IPAddress.Loopback, 0); // port 0: kernel picks a port
        listener.Start();
        try
        {
            int port = ((IPEndPoint)listener.LocalEndpoint).Port;
            var server = new Thread(() => ServeOne(listener));
            server.Start();

            string reply;
            using (var client = new TcpClient())
            {
                client.Connect(IPAddress.Loopback, port);
                NetworkStream stream = client.GetStream();
                byte[] request = Encoding.UTF8.GetBytes("ORDER suya 3\n");
                stream.Write(request, 0, request.Length);
                byte[] buf = new byte[1024];
                int n = stream.Read(buf, 0, buf.Length);
                reply = Encoding.UTF8.GetString(buf, 0, n).Trim();
            }
            server.Join();
            if (reply != "OK 6000") throw new Exception($"reply = {reply}");
            Console.WriteLine(reply);
            Console.WriteLine("ok: one order answered over a TCP connection");
        }
        finally
        {
            listener.Stop();
        }
    }
}
```

```text
OK 6000
ok: one order answered over a TCP connection
```

**Not run here:** no .NET SDK is installed on the machine this companion was checked on (`dotnet` is not found), so this example is shown unrun and the block above is its expected output, not a captured one. Its Java and Go twins above produce exactly those two lines.

## Check your understanding

1. In every language above, who sends the SYN, SYN-ACK and ACK — your code, or the kernel?
2. What does `accept` hand you, and what happens to the listening socket after that?
3. You start two copies of the server on port 4000. Where, in each language, does the second one fail, and what is the failure called?
4. Why does the example bind port 0 instead of 4000?
5. In C, what two things must you get byte-swapped by hand, and what happens if you forget?

<details>
<summary>Answers — after your attempt</summary>

1. The kernel. The handshake finishes before `accept` (or its equivalent) returns; your code only ever reads and writes data bytes.
2. A brand-new socket for that one caller. The listening socket stays open and keeps accepting.
3. At claim time: Python raises `OSError` with `EADDRINUSE` from `bind`, Go and Rust return an `AddrInUse` error from `Listen`/`bind`, Java throws `BindException` from the `ServerSocket` constructor, C gets `-1` and `EADDRINUSE` from `bind`, and C# throws a `SocketException` from `Start`.
4. Port 0 asks the kernel for a free port, so the example can never collide with a real server already on 4000 (or with a leftover copy of itself).
5. The port (`htons`) and the address (`htonl`): multi-byte numbers travel big-endian on the wire. Forgetting makes the kernel look for the byte-swapped port, and nothing answers there.

</details>

## Practice — independent task

**In the language you'd most like to use after TypeScript:** rebuild the one-order server from memory — claim a port, accept one connection, answer `ORDER suya 3` with `OK 6000`, close everything — then deliberately break it three ways in three runs: connect with nothing listening, start a second copy on the same port, and `kill` the client mid-answer. Note what your language prints or throws each time.

**Done when:** all three failures look recognisable in your language's own error type, and you can say which line of your code produced each one.

## Before moving on

You can open a listening socket in your language and say who does the handshake, who blocks, and who closes.

**Recap.** The kernel owns addresses, ports and the handshake in every language; `accept` only ever hands you finished connections. Python, Java and C# report failures as exceptions, Go and Rust as values you must check, and C as `-1` with `errno`. Port 0 is the portable way to ask for a free port.

**Next.** Back to the course: [[backend/02-networking-and-protocols/02-tcp-ip-2/index|TCP/IP 2: byte streams, timeouts and connection limits]] — and its companion in other languages is [[backend/02-networking-and-protocols/02-tcp-ip-2/in-other-languages|TCP/IP 2 in Other Languages]], written.

## Related
- [[backend/02-networking-and-protocols/01-tcp-ip-1/index|TCP/IP 1]] — the main lesson
- [[backend/02-networking-and-protocols/02-tcp-ip-2/in-other-languages|TCP/IP 2 in Other Languages]] — the same socket, with framing
- [[networking/06-tcp-connection-lifecycle|Networking: TCP Connection Lifecycle]] — the handshake, closing, and every connection state in depth
- [[networking/09-sockets-and-the-network-api|Networking: Sockets]] — the system calls under `net.createServer`
