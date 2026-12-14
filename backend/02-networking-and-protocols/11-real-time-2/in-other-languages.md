# Real-time 2 in Other Languages

> **[Intermediate]** · A companion to [[backend/02-networking-and-protocols/11-real-time-2/index|Real-time 2: The WebSocket Handshake by Hand]], which answers a WebSocket upgrade with `101 Switching Protocols` on a plain Node HTTP server — no library. Every language here does the same three things — read the upgrade request off a raw socket, compute the accept value from the client's key, write the `101` response by hand — and what changes is **whether your standard library has a hash function at all, because the handshake is one SHA-1 sum wearing a protocol costume**.

## Before you start

You can already:

- Say what an upgrade request looks like and what the server answers, header by header → [[backend/02-networking-and-protocols/11-real-time-2/index|the main lesson]], and [[backend/02-networking-and-protocols/10-real-time-1/index|Real-time 1]], the lesson before it.
- Parse an HTTP request head by hand, the blank line and all → [[backend/02-networking-and-protocols/03-http-internals-1/index|HTTP Internals 1]].
- Read code in at least one language below. Read §1, §2 and your languages.

After this lesson you will be able to:

1. Read a WebSocket upgrade request off a raw socket and find the key in it.
2. Compute `Sec-WebSocket-Accept` in your language — and say which parts your standard library does not have.
3. Write the `101` answer by hand and check it with a raw client you wrote yourself.

## Think of it like this

You phone a company's main line (an ordinary HTTP connection) and say: "I'd like to switch to the private line. My code word today is *blue-mango*." The receptionist runs a calculation only real staff would bother with and answers: "Switching you now. My answer is *7-tiger-9*." You run the same calculation; if the answers match, a real member of staff picked up, not a recorded message or an old noticeboard replaying yesterday's answer. From then on you are on the private line, and nobody follows the main line's script any more.

**Where the analogy stops working.** The calculation is not a secret — it is in a public standard, Request for Comments 6455 (RFC 6455), and anyone can run it. It proves nothing about *who* the server is; that is the job of Transport Layer Security (TLS), which is why production WebSockets run over `wss://`. It only proves the other end understood a WebSocket request instead of being a plain Hypertext Transfer Protocol (HTTP) server, a cache, or a proxy that mangled the upgrade. The freshly random key is what stops an old, recorded answer matching: yesterday's answer was computed from yesterday's key.

## 1. The same handshake, different libraries

| Language | Read the upgrade request | Compute the accept value | Write the `101` |
|---|---|---|---|
| TypeScript — Node | the `upgrade` event hands you the raw socket | `crypto.createHash("sha1")`, digest as base64 | `socket.write(...)` straight onto the socket |
| Python | `listener.accept()`, then read until the blank line | `hashlib.sha1(...)`, then `base64.b64encode(...)` | `conn.sendall(...)` |
| Go | `listener.Accept()`, then read until the blank line | `crypto/sha1`, then `encoding/base64` | `fmt.Fprintf(conn, ...)` |
| Java | `listener.accept()`, then read the `InputStream` | `MessageDigest.getInstance("SHA-1")`, then `Base64` | `getOutputStream().write(...)` |
| Rust | `listener.accept()`, then read the stream | hand-written `sha1(...)` and `base64(...)` — the standard library has neither | `stream.write_all(...)` |
| C# | `AcceptTcpClient()`, then `NetworkStream.Read(...)` | `SHA1.HashData(...)`, then `Convert.ToBase64String(...)` | `stream.Write(...)` |

Three things are the same everywhere, because the protocol in RFC 6455 fixes them: the accept value is the client's key joined to one fixed string — `258EAFA5-E914-47DA-95CA-C5AB0DC85B11` — hashed with Secure Hash Algorithm 1 (SHA-1), then written in Base64 (the alphabet of letters, digits, `+` and `/`); the answer is a status line reading `HTTP/1.1 101 Switching Protocols`, and after its blank line there is no more HTTP on that connection, only WebSocket frames; and the client checks the answer and refuses the connection if it does not match, which is why the main lesson can break the whole handshake by changing one character of the fixed string.

What genuinely changes is where the hash lives. Python, Go, Java, C# and Node all have SHA-1 and Base64 in the standard library, so the sum is two calls. Rust's standard library has no hash functions at all, so the Rust example below hand-writes both — labelled as such, because a teaching program should not pretend a library is there. Errors follow the usual split: exceptions in Python, Java and C#, returned error values in Go and Rust. One deliberate simplification, shared by all five: after writing the `101`, the server closes the socket, because this lesson ends at the handshake — the main lesson holds the socket open for the frames of the next lesson, and §1 of that companion takes it from there.

## Terms used in this lesson

1. **Upgrade**: This is an HTTP/1.1 mechanism where the client asks to switch the connection to another protocol, with `Connection: Upgrade` and `Upgrade: websocket` in the request.
2. **`101 Switching Protocols`**: This is the status code that says yes, switching. After its blank line there is no more HTTP on this connection.
3. **`Sec-WebSocket-Key`**: This is 16 random bytes, Base64-encoded, that the client sends to prove this request is fresh.
4. **`Sec-WebSocket-Accept`**: This is the server's answer: the key joined to the fixed string `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`, hashed with SHA-1, then Base64-encoded.
5. **SHA-1 (Secure Hash Algorithm 1)**: This is a hash function: it turns any input into 20 bytes, and the same input always gives the same 20 bytes.
6. **Base64**: This is a way to write any bytes using only letters, digits, `+` and `/`, so the 20 hash bytes can travel inside a header.
7. **`Origin`**: This is the header a browser adds saying which website the page that opened the connection came from. The handshake does not check it — your server must, before it sends `101`.

## 2. Python

`hashlib.sha1` and `base64.b64encode` are the whole sum, and a socket is a `socket.socket` object whose calls block. The server runs on a thread only because this one program is also its own client; the socket timeout exists so a mistake fails loudly in five seconds instead of hanging the run forever. Errors are exceptions, and the `with` block closes the socket when the work is done.

Save as `main.py`, run with `python3 main.py`. It binds port 0, so the kernel picks a free port and the example can never collide with a real server:

```python
import base64
import hashlib
import socket
import threading

GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"  # fixed by RFC 6455
KEY = "dGhlIHNhbXBsZSBub25jZQ=="  # the example key from RFC 6455


def accept_value(key: str) -> str:
    digest = hashlib.sha1((key + GUID).encode("utf-8")).digest()
    return base64.b64encode(digest).decode("ascii")


def read_head(conn: socket.socket) -> str:
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = conn.recv(1024)
        if not chunk:
            break
        data += chunk
    return data.decode("utf-8")


def serve_one(listener: socket.socket) -> None:
    conn, _addr = listener.accept()
    with conn:
        conn.settimeout(5)
        key = ""
        for line in read_head(conn).split("\r\n"):
            if line.lower().startswith("sec-websocket-key:"):
                key = line.split(":", 1)[1].strip()
        response = (
            "HTTP/1.1 101 Switching Protocols\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Accept: {accept_value(key)}\r\n\r\n"
        )
        conn.sendall(response.encode("utf-8"))


def main() -> None:
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))  # port 0: the kernel picks a free port
    listener.listen(5)
    port = listener.getsockname()[1]

    thread = threading.Thread(target=serve_one, args=(listener,), daemon=True)
    thread.start()

    with socket.create_connection(("127.0.0.1", port), timeout=5) as client:
        client.sendall((
            "GET /live HTTP/1.1\r\n"
            "Host: 127.0.0.1\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {KEY}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        ).encode("utf-8"))
        lines = read_head(client).split("\r\n")
    thread.join(timeout=2)
    listener.close()

    accept_line = next(line for line in lines if line.startswith("Sec-WebSocket-Accept:"))
    assert lines[0] == "HTTP/1.1 101 Switching Protocols", lines[0]
    assert accept_line == "Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=", accept_line
    print(lines[0])
    print(accept_line)
    print("ok: handshake completed over a loopback socket")


if __name__ == "__main__":
    main()
```

```text
HTTP/1.1 101 Switching Protocols
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
ok: handshake completed over a loopback socket
```

**Verified here:** `python3 main.py` — checked with Python 3.14.10. The accept value is the one RFC 6455 works out for this exact key, and the client in the example refuses any other answer by assertion.

## 3. Go

`crypto/sha1` and `encoding/base64` are standard-library packages, so the sum is `sha1.Sum(...)` and `base64.StdEncoding.EncodeToString(...)`. The idiomatic shape is `go serveOne(listener)` per connection — a goroutine costs a few kilobytes — and there are no exceptions: every call returns an `error` value the example checks instead of catching. `SetDeadline` gives the reads a five-second expiry so a broken peer cannot hang the run.

Save as `main.go`, run with `go run main.go`:

```go
package main

import (
	"bytes"
	"crypto/sha1"
	"encoding/base64"
	"fmt"
	"log"
	"net"
	"strings"
	"time"
)

const guid = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11" // fixed by RFC 6455
const key = "dGhlIHNhbXBsZSBub25jZQ=="              // the example key from RFC 6455

func acceptValue(k string) string {
	digest := sha1.Sum([]byte(k + guid))
	return base64.StdEncoding.EncodeToString(digest[:])
}

func readHead(conn net.Conn) (string, error) {
	var buf []byte
	tmp := make([]byte, 1024)
	for !bytes.Contains(buf, []byte("\r\n\r\n")) {
		n, err := conn.Read(tmp)
		if n > 0 {
			buf = append(buf, tmp[:n]...)
		}
		if err != nil {
			return string(buf), err
		}
	}
	return string(buf), nil
}

func serveOne(listener net.Listener) {
	conn, err := listener.Accept()
	if err != nil {
		return
	}
	defer conn.Close()
	conn.SetDeadline(time.Now().Add(5 * time.Second))
	head, err := readHead(conn)
	if err != nil {
		return
	}
	k := ""
	for _, line := range strings.Split(head, "\r\n") {
		if strings.HasPrefix(strings.ToLower(line), "sec-websocket-key:") {
			k = strings.TrimSpace(line[strings.Index(line, ":")+1:])
		}
	}
	fmt.Fprintf(conn,
		"HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: %s\r\n\r\n",
		acceptValue(k))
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
	conn.SetDeadline(time.Now().Add(5 * time.Second))
	fmt.Fprintf(conn,
		"GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: %s\r\nSec-WebSocket-Version: 13\r\n\r\n",
		key)
	head, err := readHead(conn)
	if err != nil {
		log.Fatal(err)
	}
	lines := strings.Split(head, "\r\n")
	acceptLine := ""
	for _, line := range lines {
		if strings.HasPrefix(line, "Sec-WebSocket-Accept:") {
			acceptLine = line
		}
	}
	if lines[0] != "HTTP/1.1 101 Switching Protocols" {
		log.Fatalf("status line = %q", lines[0])
	}
	if acceptLine != "Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=" {
		log.Fatalf("accept line = %q", acceptLine)
	}
	fmt.Println(lines[0])
	fmt.Println(acceptLine)
	fmt.Println("ok: handshake completed over a loopback socket")
}
```

```text
HTTP/1.1 101 Switching Protocols
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
ok: handshake completed over a loopback socket
```

**Verified here:** `go run main.go` — checked with Go 1.26.10. The sum runs through `crypto/sha1`, which is the standard-library answer Go code reaches for when no WebSocket library is involved.

## 4. Java

`MessageDigest.getInstance("SHA-1")` and `java.util.Base64` are the JDK's (Java Development Kit) built-ins, and the checked exceptions are part of the shape: `main` declares `throws Exception`, the serving thread catches `IOException` so one bad caller cannot take the listener down, and try-with-resources closes both sockets. Blocking reads park a thread per connection; a real server would use a thread pool, or virtual threads on Java 21.

Save as `WsHandshake.java`, run with `javac WsHandshake.java && java WsHandshake`:

```java
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Base64;

public final class WsHandshake {
    static final String GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"; // fixed by RFC 6455
    static final String KEY = "dGhlIHNhbXBsZSBub25jZQ=="; // the example key from RFC 6455

    static String acceptValue(String key) throws Exception {
        byte[] digest = MessageDigest.getInstance("SHA-1")
                .digest((key + GUID).getBytes(StandardCharsets.UTF_8));
        return Base64.getEncoder().encodeToString(digest);
    }

    static boolean containsHeadEnd(byte[] data) {
        for (int i = 0; i + 3 < data.length; i++) {
            if (data[i] == '\r' && data[i + 1] == '\n' && data[i + 2] == '\r' && data[i + 3] == '\n') {
                return true;
            }
        }
        return false;
    }

    static String readHead(InputStream in) throws IOException {
        ByteArrayOutputStream data = new ByteArrayOutputStream();
        byte[] buf = new byte[1024];
        while (!containsHeadEnd(data.toByteArray())) {
            int n = in.read(buf);
            if (n < 0) {
                break;
            }
            data.write(buf, 0, n);
        }
        return data.toString(StandardCharsets.UTF_8);
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket listener = new ServerSocket(0, 5, InetAddress.getLoopbackAddress())) {
            int port = listener.getLocalPort(); // port 0 asked the kernel for a free port
            Thread server = new Thread(() -> serveOne(listener));
            server.start();

            String[] lines;
            try (Socket client = new Socket(InetAddress.getLoopbackAddress(), port)) {
                client.setSoTimeout(5000);
                client.getOutputStream().write((
                        "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\n"
                        + "Connection: Upgrade\r\nSec-WebSocket-Key: " + KEY + "\r\n"
                        + "Sec-WebSocket-Version: 13\r\n\r\n").getBytes(StandardCharsets.UTF_8));
                client.getOutputStream().flush();
                lines = readHead(client.getInputStream()).split("\r\n");
            }
            server.join();
            String acceptLine = "";
            for (String line : lines) {
                if (line.startsWith("Sec-WebSocket-Accept:")) {
                    acceptLine = line;
                }
            }
            if (!lines[0].equals("HTTP/1.1 101 Switching Protocols")) {
                throw new AssertionError(lines[0]);
            }
            if (!acceptLine.equals("Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=")) {
                throw new AssertionError(acceptLine);
            }
            System.out.println(lines[0]);
            System.out.println(acceptLine);
            System.out.println("ok: handshake completed over a loopback socket");
        }
    }

    static void serveOne(ServerSocket listener) {
        try (Socket conn = listener.accept()) {
            conn.setSoTimeout(5000);
            String key = "";
            for (String line : readHead(conn.getInputStream()).split("\r\n")) {
                if (line.toLowerCase().startsWith("sec-websocket-key:")) {
                    key = line.substring(line.indexOf(':') + 1).trim();
                }
            }
            String response = "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\n"
                    + "Connection: Upgrade\r\nSec-WebSocket-Accept: " + acceptValue(key) + "\r\n\r\n";
            conn.getOutputStream().write(response.getBytes(StandardCharsets.UTF_8));
            conn.getOutputStream().flush();
        } catch (IOException ignored) {
            // One bad connection must not take the listener down.
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
    }
}
```

```text
HTTP/1.1 101 Switching Protocols
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
ok: handshake completed over a loopback socket
```

**Verified here:** `javac WsHandshake.java && java WsHandshake` — checked with Java 21.0.13. `MessageDigest` is slower to reach for than the others — one string naming the algorithm, looked up at runtime — because the JDK offers hashing as a provider framework rather than a direct call.

## 5. Rust

Rust's standard library has no SHA-1 and no Base64 — hashing lives in external crates, and this companion takes no network installs — so `sha1(...)` and `base64(...)` below are hand-written from the algorithm's padding, word-expansion and round rules, and checked against the RFC 6455 example. That is the honest shape of it: keep the hand-written sum small, name it as your own, and reach for a maintained crate (the main lesson names `tokio-tungstenite`) in real code. The socket half needs no help: `TcpListener::bind` on port 0, a thread per connection, and a stream that owns its socket and closes it on drop. Failures are `Result` values, so the example uses `expect` (panic loudly — right for a teaching program).

Save as `main.rs`, run with `rustc main.rs -o main && ./main`:

```rust
use std::io::{Read, Write};
use std::net::{TcpListener, TcpStream};
use std::thread;
use std::time::Duration;

const GUID: &str = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"; // fixed by RFC 6455
const KEY: &str = "dGhlIHNhbXBsZSBub25jZQ=="; // the example key from RFC 6455

// Hand-written SHA-1 (no crates): pad to a multiple of 64 bytes with a
// 1 bit, zeros, then the 64-bit message length in bits, then run the
// 80 rounds over each 64-byte block.
fn sha1(input: &[u8]) -> [u8; 20] {
    let mut h: [u32; 5] = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0];
    let bitlen = (input.len() as u64) * 8;
    let mut msg = input.to_vec();
    msg.push(0x80);
    while msg.len() % 64 != 56 {
        msg.push(0);
    }
    msg.extend_from_slice(&bitlen.to_be_bytes());
    for chunk in msg.chunks_exact(64) {
        let mut w = [0u32; 80];
        for i in 0..16 {
            w[i] = u32::from_be_bytes([
                chunk[4 * i],
                chunk[4 * i + 1],
                chunk[4 * i + 2],
                chunk[4 * i + 3],
            ]);
        }
        for i in 16..80 {
            w[i] = (w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16]).rotate_left(1);
        }
        let (mut a, mut b, mut c, mut d, mut e) = (h[0], h[1], h[2], h[3], h[4]);
        for i in 0..80 {
            let (f, k) = match i {
                0..=19 => ((b & c) | (!b & d), 0x5A827999u32),
                20..=39 => (b ^ c ^ d, 0x6ED9EBA1),
                40..=59 => ((b & c) | (b & d) | (c & d), 0x8F1BBCDC),
                _ => (b ^ c ^ d, 0xCA62C1D6),
            };
            let tmp = a
                .rotate_left(5)
                .wrapping_add(f)
                .wrapping_add(e)
                .wrapping_add(k)
                .wrapping_add(w[i]);
            e = d;
            d = c;
            c = b.rotate_left(30);
            b = a;
            a = tmp;
        }
        h[0] = h[0].wrapping_add(a);
        h[1] = h[1].wrapping_add(b);
        h[2] = h[2].wrapping_add(c);
        h[3] = h[3].wrapping_add(d);
        h[4] = h[4].wrapping_add(e);
    }
    let mut out = [0u8; 20];
    for i in 0..5 {
        out[4 * i..4 * i + 4].copy_from_slice(&h[i].to_be_bytes());
    }
    out
}

// Hand-written Base64 for the 20 digest bytes (no crates).
fn base64(data: &[u8]) -> String {
    const ALPHABET: &[u8; 64] =
        b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    let mut out = String::new();
    for chunk in data.chunks(3) {
        let b0 = chunk[0] as u32;
        let b1 = *chunk.get(1).unwrap_or(&0) as u32;
        let b2 = *chunk.get(2).unwrap_or(&0) as u32;
        let n = (b0 << 16) | (b1 << 8) | b2;
        out.push(ALPHABET[(n >> 18) as usize & 63] as char);
        out.push(ALPHABET[(n >> 12) as usize & 63] as char);
        out.push(if chunk.len() > 1 {
            ALPHABET[(n >> 6) as usize & 63] as char
        } else {
            '='
        });
        out.push(if chunk.len() > 2 {
            ALPHABET[n as usize & 63] as char
        } else {
            '='
        });
    }
    out
}

fn accept_value(key: &str) -> String {
    base64(&sha1(format!("{key}{GUID}").as_bytes()))
}

fn contains_head_end(data: &[u8]) -> bool {
    data.windows(4).any(|w| w == b"\r\n\r\n")
}

fn read_head(stream: &mut TcpStream) -> String {
    let mut data = Vec::new();
    let mut buf = [0u8; 1024];
    while !contains_head_end(&data) {
        match stream.read(&mut buf) {
            Ok(0) | Err(_) => break,
            Ok(n) => data.extend_from_slice(&buf[..n]),
        }
    }
    String::from_utf8_lossy(&data).to_string()
}

fn key_from(head: &str) -> &str {
    for line in head.split("\r\n") {
        if line.to_lowercase().starts_with("sec-websocket-key:") {
            return line.split(':').nth(1).unwrap_or("").trim();
        }
    }
    ""
}

fn serve_one(listener: TcpListener) {
    let Ok((mut conn, _addr)) = listener.accept() else {
        return;
    };
    let _ = conn.set_read_timeout(Some(Duration::from_secs(5)));
    let key = key_from(&read_head(&mut conn)).to_string();
    let response = format!(
        "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: {}\r\n\r\n",
        accept_value(&key)
    );
    let _ = conn.write_all(response.as_bytes());
}

fn main() {
    let listener = TcpListener::bind("127.0.0.1:0").expect("bind"); // port 0: kernel picks a port
    let addr = listener.local_addr().expect("local addr");
    let server = thread::spawn(move || serve_one(listener));

    let mut client = TcpStream::connect(addr).expect("connect");
    client
        .set_read_timeout(Some(Duration::from_secs(5)))
        .expect("timeout");
    client
        .write_all(
            format!(
                "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {KEY}\r\nSec-WebSocket-Version: 13\r\n\r\n"
            )
            .as_bytes(),
        )
        .expect("write");
    let head = read_head(&mut client);
    let _ = server.join();

    let lines: Vec<&str> = head.split("\r\n").collect();
    let accept_line = lines
        .iter()
        .find(|line| line.starts_with("Sec-WebSocket-Accept:"))
        .expect("accept line");
    assert_eq!(lines[0], "HTTP/1.1 101 Switching Protocols");
    assert_eq!(*accept_line, "Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=");
    println!("{}", lines[0]);
    println!("{accept_line}");
    println!("ok: handshake completed over a loopback socket");
}
```

```text
HTTP/1.1 101 Switching Protocols
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
ok: handshake completed over a loopback socket
```

**Verified here:** `rustc main.rs -o main && ./main` — checked with Rust 1.96.0. The hand-written `sha1(...)` reproduces the RFC 6455 digest (first bytes `b3 7a 4f 2c`, same sum as the main lesson's `openssl` command) and the `abc` test vector; no crate is involved anywhere in this section.

## 6. C#

`SHA1.HashData(...)` is a one-call static with no object to dispose, and `Convert.ToBase64String(...)` is the Base64 writer — the two halves of the sum are both in `System.Security.Cryptography` and `System`. The example uses the synchronous `TcpListener` and `NetworkStream` methods so it stays readable next to the others; production ASP.NET Core code uses `AcceptTcpClientAsync` and `ReadAsync`, so a blocked read costs no thread. Errors are exceptions, and `using` declarations dispose the sockets deterministically.

Save as `Program.cs` (any modern .NET project: `dotnet new console`, replace its `Program.cs`, then `dotnet run`):

```csharp
using System;
using System.Collections.Generic;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Security.Cryptography;
using System.Text;
using System.Threading;

static class Program
{
    const string Guid = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"; // fixed by RFC 6455
    const string Key = "dGhlIHNhbXBsZSBub25jZQ=="; // the example key from RFC 6455

    static string AcceptValue(string key)
    {
        byte[] digest = SHA1.HashData(Encoding.UTF8.GetBytes(key + Guid));
        return Convert.ToBase64String(digest);
    }

    static bool ContainsHeadEnd(List<byte> data)
    {
        for (int i = 0; i + 3 < data.Count; i++)
        {
            if (data[i] == '\r' && data[i + 1] == '\n' && data[i + 2] == '\r' && data[i + 3] == '\n')
                return true;
        }
        return false;
    }

    static string ReadHead(NetworkStream stream)
    {
        var data = new List<byte>();
        byte[] buf = new byte[1024];
        while (!ContainsHeadEnd(data))
        {
            int n = stream.Read(buf, 0, buf.Length);
            if (n <= 0) break;
            for (int i = 0; i < n; i++) data.Add(buf[i]);
        }
        return Encoding.UTF8.GetString(data.ToArray());
    }

    static void ServeOne(TcpListener listener)
    {
        try
        {
            using TcpClient conn = listener.AcceptTcpClient();
            conn.ReceiveTimeout = 5000;
            NetworkStream stream = conn.GetStream();
            string key = "";
            foreach (string line in ReadHead(stream).Split(new[] { "\r\n" }, StringSplitOptions.None))
            {
                if (line.ToLower().StartsWith("sec-websocket-key:"))
                    key = line.Substring(line.IndexOf(':') + 1).Trim();
            }
            string response = "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\n"
                + "Connection: Upgrade\r\nSec-WebSocket-Accept: " + AcceptValue(key) + "\r\n\r\n";
            byte[] bytes = Encoding.UTF8.GetBytes(response);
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

            string[] lines;
            using (var client = new TcpClient())
            {
                client.ReceiveTimeout = 5000;
                client.Connect(IPAddress.Loopback, port);
                NetworkStream stream = client.GetStream();
                string request = "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\n"
                    + "Connection: Upgrade\r\nSec-WebSocket-Key: " + Key + "\r\n"
                    + "Sec-WebSocket-Version: 13\r\n\r\n";
                byte[] bytes = Encoding.UTF8.GetBytes(request);
                stream.Write(bytes, 0, bytes.Length);
                lines = ReadHead(stream).Split(new[] { "\r\n" }, StringSplitOptions.None);
            }
            server.Join();
            string acceptLine = "";
            foreach (string line in lines)
            {
                if (line.StartsWith("Sec-WebSocket-Accept:")) acceptLine = line;
            }
            if (lines[0] != "HTTP/1.1 101 Switching Protocols")
                throw new Exception($"status line = {lines[0]}");
            if (acceptLine != "Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=")
                throw new Exception($"accept line = {acceptLine}");
            Console.WriteLine(lines[0]);
            Console.WriteLine(acceptLine);
            Console.WriteLine("ok: handshake completed over a loopback socket");
        }
        finally
        {
            listener.Stop();
        }
    }
}
```

```text
HTTP/1.1 101 Switching Protocols
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
ok: handshake completed over a loopback socket
```

**Not run here:** no .NET SDK is installed on the machine this companion was checked on (`dotnet` is not found), so this example is shown unrun and the block above is its expected output, not a captured one. Its Python, Go, Java and Rust twins above produce exactly those three lines.

## Why there is no C section

C can write the `101` line onto a socket as happily as any language here — the socket calls are its home ground, as [[backend/02-networking-and-protocols/01-tcp-ip-1/in-other-languages|TCP/IP 1 in Other Languages]] shows. What this lesson adds on top of the socket is a hash: SHA-1 over the key plus the fixed string, Base64-encoded. ISO C's standard library has neither, so a C version must either link an outside library such as OpenSSL or hand-write SHA-1 first — and that hand-written hash becomes the section, with the handshake as a passenger. The raw-socket half of the lesson is already shown at standard-library level by the Go and Rust sections, whose sockets are just as bare, so C is left out here deliberately. It returns in the next companion, where the lesson's own work is frame bytes — the one place C's home ground is the thing being taught.

## Check your understanding

1. What status code accepts the upgrade, and what carries the connection after the blank line that follows it?
2. A client sends `Sec-WebSocket-Key: x3JJHMbDL1EzLkh9GBhXDw==`. What must `Sec-WebSocket-Accept` be, using the rule Base64 of the SHA-1 of the key joined to `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`?
3. Who generates the key, who computes the accept value, and who checks whose answer?
4. If the sum is public and proves no identity, why does the handshake bother with a fresh random key and a computed answer at all?
5. A page on a hostile site opens a WebSocket to your server while its visitor is logged in to you. The accept sum matches anyway. What should have stopped it, and what will not?

<details>
<summary>Answers — after your attempt</summary>

1. `101 Switching Protocols`. After the blank line there is no more HTTP on that connection — only WebSocket frames.
2. `HSmrc0sMlYUkAGmm5OPpG2HaGWk=`. Join the key to the fixed string, take SHA-1, Base64-encode the 20 bytes — the same three steps every example above runs.
3. The client generates the random key and sends it; the server computes the accept value from that key; the client recomputes it and refuses the connection if the answers differ.
4. To prove the server actually understood a WebSocket request, rather than an ordinary HTTP server, a cache or a muddled proxy answering by accident. A fresh key means an old or cached answer cannot match this connection, so the client only switches protocol when a real WebSocket server deliberately agreed.
5. Your server checking the `Origin` header before sending `101`. CORS (Cross-Origin Resource Sharing) protects `fetch` but does not apply to WebSocket upgrades, TLS only encrypts, and anyone can compute the accept sum — the browser does send the page's origin, so the server can refuse the connection itself.

</details>

## Practice — independent task

**In the language you'd most like to use after TypeScript:** rebuild this handshake from memory — read the upgrade head off a raw socket, compute the accept value, write the `101` — then break it three ways in three runs: flip one character of the fixed string, send the request with no `Sec-WebSocket-Key`, and connect with a plain HTTP request instead of an upgrade. Note what your own client and server each do.

**Done when:** your client refuses the flipped-string server before printing anything, you can name which line of your server noticed the missing key, and you can say what a plain HTTP request to the same address should get instead of `101`.

## Before moving on

You can complete a WebSocket handshake by hand in your language, and you know which sum your standard library will and will not do for you.

**Recap.** A WebSocket starts as an HTTP upgrade request carrying a fresh random key; the server answers `101` with Base64 of the SHA-1 of key-plus-fixed-string, and the client switches only if its own recomputation matches. Python, Go, Java and C# get the hash from the standard library; Rust hand-writes it. The sum proves the server meant WebSocket — it is not login, not an origin check and not encryption.

**Next.** Back to the course: [[backend/02-networking-and-protocols/12-real-time-3/index|Real-time 3: Reading and Writing WebSocket Frames]] — and its companion in other languages is [[backend/02-networking-and-protocols/12-real-time-3/in-other-languages|Real-time 3 in Other Languages]], written.

## Related

- [[backend/02-networking-and-protocols/11-real-time-2/index|Real-time 2]] — the main lesson
- [[backend/02-networking-and-protocols/12-real-time-3/in-other-languages|Real-time 3 in Other Languages]] — frames on the switched connection
- [[backend/08-cross-cutting/06-security-headers-and-cors-2/index|Security Headers and CORS 2]] — why CORS protects `fetch` but not WebSockets
- [[networking/11-http-evolution/index|Networking: HTTP and Its Evolution]] — the Upgrade mechanism in HTTP/1.1
