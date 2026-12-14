# HTTP Internals 1 in Other Languages

> **[Beginner→Intermediate]** · A companion to [[backend/02-networking-and-protocols/03-http-internals-1/index|HTTP Internals 1: the message on the wire]], which parses real HTTP/1.1 (Hypertext Transfer Protocol, version 1.1) by hand on a TypeScript TCP socket. The five languages below parse the same bytes the same way — find the blank line, then read exactly `Content-Length` bytes — and what changes is **what a "character" is in your string type, because `Content-Length` counts bytes and your language's length may not**.

## Before you start

You can already:

- Read a raw HTTP request line by line, and say how a server knows where the headers end and where the body ends → [[backend/02-networking-and-protocols/03-http-internals-1/index|the main lesson]].
- Read code in at least one language below. Read §1, §2 and your languages.

After this lesson you will be able to:

1. Parse a request head and write a response head by hand in your language.
2. Compute a correct `Content-Length` for a body containing ₦, in your language's string type.
3. Name the standard-library or framework server that does this parsing for you in your language.

## Think of it like this

A telegram: the first line is the instruction ("POST /orders"), the next lines are labelled particulars (who it is for, how long the message is), then a blank line, then the message itself. The label that matters here — "25 long" — counts *characters on the telegram's tape*, which were bytes all along: a ₦ on the tape takes three slots, not one. Every server in this lesson is a clerk who counts tape slots, in a language whose own ruler may count letters instead.

**Where the analogy stops working.** Telegrams arrive whole. HTTP arrives in TCP chunks, so the clerk must keep reading — head first, body second — and wait whenever the tape pauses mid-message, with a timeout to stop a clerk waiting for ever. That waiting is the framing from [[backend/02-networking-and-protocols/02-tcp-ip-2/index|TCP/IP 2]] wearing HTTP's two rules: a blank line for the head, a length for the body.

## 1. The same parse, and the length trap

| Language | A String's length counts… | Correct `Content-Length` | The real server you'd use |
|---|---|---|---|
| TypeScript — Node | UTF-16 code units | `Buffer.byteLength(body)` | `node:http` |
| Python | Unicode characters (code points) | `len(body.encode("utf-8"))` | `http.server`, or a framework on top of it |
| Go | bytes — a string *is* `[]byte` | `len(body)` | `net/http` |
| Java | UTF-16 code units | `body.getBytes(StandardCharsets.UTF_8).length` | `com.sun.net.httpserver`, or a framework |
| Rust | bytes — a `String` *is* UTF-8 bytes | `body.len()` | no stdlib HTTP server: `hyper` / Axum on a `TcpListener` |
| C# | UTF-16 code units | `Encoding.UTF8.GetBytes(body).Length` | ASP.NET Core (Kestrel) |

The ₦ row is the whole lesson in one character: `₦1500` is 5 characters and 7 bytes in UTF-8 (Unicode Transformation Format, 8-bit form: the encoding that turns every Unicode character into 1 to 4 bytes). In Go and Rust the answer is free, because their strings are byte arrays and `len` counts bytes; a bug there takes some effort. In Python, Java and C# the obvious `len` / `length` / `Length` all count characters or UTF-16 units — `₦` happens to be one UTF-16 unit, so a Java or C# server sending `body.Length` for the menu body below would declare 33 and the client would stop two bytes early, *inside* the last naira sign. Same trap as the main lesson, different ruler.

Note what the examples keep from the main lesson's server: accumulate bytes, find `\r\n\r\n`, parse the head, wait for the body. Note also what they drop: the idle timeout and header-size cap from TCP/IP 2 and this lesson's "what this server still gets wrong" — the right-hand column is where those live in real code, which is exactly why nobody ships the hand-rolled version.

## Terms used in this lesson

1. **Request line**: This is the first line of a request: method, path and version, like `POST /orders HTTP/1.1`.
2. **Status line**: This is the first line of a response: version, status code and reason, like `HTTP/1.1 201 Created`.
3. **Header**: This is one `Name: value` line in the head. Names ignore capital letters, which is why every parser below lower-cases them.
4. **Head and body**: This is the split at the blank line (`\r\n\r\n`): everything before it is lines of text; everything after it is the body, only whose length a header gives.
5. **`Content-Length`**: This is the number of *bytes* in the body, written in the head before the body starts. It is a byte count even — especially — when the body is text.
6. **UTF-8**: This is the byte encoding for Unicode text. ASCII characters take 1 byte, ₦ takes 3, and lengths on the wire are always in these bytes.
7. **CRLF**: This is the two bytes `\r\n` (carriage return, line feed) ending every line of the head and the chunk framing in the next lesson.

## 2. Python

Work in bytes at the socket and decode only the head (`latin-1`, which maps bytes 0–255 one-to-one, so no byte can break the parse) and the body (`utf-8`) separately. The trap is one line: `len(body)` on a Python `str` counts characters, so `respond` encodes first and counts the bytes. The real equivalent is `http.server.ThreadingHTTPServer` with a `BaseHTTPRequestHandler` subclass — it parses the head, hands you `self.path` and the headers, and leaves the body and `Content-Length` as your job, which is why frameworks (Flask, FastAPI) exist above it. The two small `extract` helpers are deliberately *not* a JSON parser; the point is the wire shape, and the main lesson's server makes the same simplification with `JSON.parse` available.

Save as `main.py`, run with `python3 main.py`. It serves `GET /menu`, which carries the naira prices, then `POST /orders` with the lesson's 25-byte body, each on its own connection because the response says `Connection: close`:

```python
import socket
import threading

MENU = '{"jollof":"₦1500","suya":"₦2000"}'


def parse_head(head: str):
    lines = head.split("\r\n")
    method, path = lines[0].split(" ")[:2]
    headers = {}
    for line in lines[1:]:
        name, _, value = line.partition(":")
        headers[name.strip().lower()] = value.strip()
    return method, path, headers


def respond(status: int, reason: str, body: str) -> bytes:
    body_bytes = body.encode("utf-8")
    head = (
        f"HTTP/1.1 {status} {reason}\r\n"
        "Content-Type: application/json\r\n"
        f"Content-Length: {len(body_bytes)}\r\n"  # bytes, not characters
        "Connection: close\r\n"
        "\r\n"
    )
    return head.encode("ascii") + body_bytes


def extract(body: str, key: str):
    if key == "dish":
        marker = '"dish":"'
        start = body.find(marker)
        if start == -1:
            return None
        start += len(marker)
        return body[start:body.find('"', start)]
    marker = '"qty":'
    start = body.find(marker)
    if start == -1:
        return None
    start += len(marker)
    end = start
    while end < len(body) and body[end].isdigit():
        end += 1
    digits = body[start:end]
    return int(digits) if digits else None


def route(method: str, path: str, body: str) -> bytes:
    if method == "GET" and path == "/menu":
        return respond(200, "OK", MENU)
    if method == "POST" and path == "/orders":
        dish, qty = extract(body, "dish"), extract(body, "qty")
        if dish is None or qty is None:
            return respond(400, "Bad Request", '{"error":"body is not JSON"}')
        return respond(201, "Created", '{"dish":"%s","qty":%d}' % (dish, qty))
    return respond(404, "Not Found", '{"error":"no such page"}')


def read_request(conn: socket.socket):
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = conn.recv(1024)
        if not chunk:
            break
        data += chunk
    head_bytes, _, rest = data.partition(b"\r\n\r\n")
    method, path, headers = parse_head(head_bytes.decode("latin-1"))
    length = int(headers.get("content-length") or 0)
    while len(rest) < length:
        chunk = conn.recv(1024)
        if not chunk:
            break
        rest += chunk
    return method, path, rest[:length].decode("utf-8")


def serve_two(listener: socket.socket) -> None:
    for _ in range(2):  # the test client makes two connections, then is done
        conn, _addr = listener.accept()
        with conn:
            conn.sendall(route(*read_request(conn)))


def ask(port: int, raw: bytes) -> str:
    with socket.create_connection(("127.0.0.1", port)) as client:
        client.sendall(raw)
        chunks = []
        while True:
            chunk = client.recv(1024)
            if not chunk:
                break
            chunks.append(chunk)
    return b"".join(chunks).decode("utf-8")


def show(response: str) -> None:
    head, _, body = response.partition("\r\n\r\n")
    lines = head.split("\r\n")
    print(lines[0])
    print(next(line for line in lines if line.startswith("Content-Length:")))
    print(body)


def main() -> None:
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(5)
    port = listener.getsockname()[1]
    thread = threading.Thread(target=serve_two, args=(listener,), daemon=True)
    thread.start()

    show(ask(port, b"GET /menu HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"))
    show(ask(port, (
        b"POST /orders HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Type: application/json\r\n"
        b"Content-Length: 25\r\nConnection: close\r\n\r\n"
        b'{"dish":"jollof","qty":2}'
    )))
    thread.join(timeout=2)
    listener.close()
    print("ok: Content-Length counts bytes, not characters")


if __name__ == "__main__":
    main()
```

```text
HTTP/1.1 200 OK
Content-Length: 37
{"jollof":"₦1500","suya":"₦2000"}
HTTP/1.1 201 Created
Content-Length: 25
{"dish":"jollof","qty":2}
ok: Content-Length counts bytes, not characters
```

**Verified here:** `python3 main.py` — checked with Python 3.14.10. The menu body is 33 characters and 37 bytes; a Python server that wrote `len(body)` would declare 33, and the client above would print a body ending mid-sign.

## 3. Go

Go is the language where this lesson's trap mostly cannot happen: a `string` is bytes, `len` counts bytes, and the ₦ costs 3 without anyone asking. `strings.Cut` and `strings.SplitN` handle the head; `bytes.Index` finds `\r\n\r\n` in the accumulated `[]byte`. The real server is `net/http`: `http.HandleFunc` receives a `*http.Request` whose head is already parsed and whose `ContentLength` and `Body` reader are set up, and `w.Write` writes the status line and headers for you — add an explicit `Content-Length` header only when you know it before writing. That is the standard this hand-rolled version is measured against.

Save as `main.go`, run with `go run main.go`:

```go
package main

import (
	"bytes"
	"fmt"
	"io"
	"log"
	"net"
	"strconv"
	"strings"
)

const menu = `{"jollof":"₦1500","suya":"₦2000"}`

func parseHead(head string) (method, path string, headers map[string]string) {
	lines := strings.Split(head, "\r\n")
	first := strings.SplitN(lines[0], " ", 3)
	method, path = first[0], first[1]
	headers = map[string]string{}
	for _, line := range lines[1:] {
		name, value, _ := strings.Cut(line, ":")
		headers[strings.ToLower(strings.TrimSpace(name))] = strings.TrimSpace(value)
	}
	return method, path, headers
}

func respond(status int, reason, body string) string {
	// len(body) is already a byte count in Go: a string is bytes.
	return fmt.Sprintf("HTTP/1.1 %d %s\r\nContent-Type: application/json\r\nContent-Length: %d\r\nConnection: close\r\n\r\n%s",
		status, reason, len(body), body)
}

func extractDish(body string) (string, bool) {
	const marker = `"dish":"`
	start := strings.Index(body, marker)
	if start < 0 {
		return "", false
	}
	start += len(marker)
	end := strings.Index(body[start:], `"`)
	if end < 0 {
		return "", false
	}
	return body[start : start+end], true
}

func extractQty(body string) (int, bool) {
	const marker = `"qty":`
	start := strings.Index(body, marker)
	if start < 0 {
		return 0, false
	}
	start += len(marker)
	end := start
	for end < len(body) && body[end] >= '0' && body[end] <= '9' {
		end++
	}
	qty, err := strconv.Atoi(body[start:end])
	return qty, err == nil && end > start
}

func route(method, path, body string) string {
	if method == "GET" && path == "/menu" {
		return respond(200, "OK", menu)
	}
	if method == "POST" && path == "/orders" {
		dish, okDish := extractDish(body)
		qty, okQty := extractQty(body)
		if !okDish || !okQty {
			return respond(400, "Bad Request", `{"error":"body is not JSON"}`)
		}
		return respond(201, "Created", fmt.Sprintf(`{"dish":"%s","qty":%d}`, dish, qty))
	}
	return respond(404, "Not Found", `{"error":"no such page"}`)
}

func readRequest(conn net.Conn) (method, path, body string) {
	var data []byte
	buf := make([]byte, 1024)
	for {
		if idx := bytes.Index(data, []byte("\r\n\r\n")); idx >= 0 {
			_, _, headers := parseHead(string(data[:idx]))
			length, _ := strconv.Atoi(headers["content-length"])
			if len(data) >= idx+4+length {
				method, path, _ = parseHead(string(data[:idx]))
				return method, path, string(data[idx+4 : idx+4+length])
			}
		}
		n, err := conn.Read(buf)
		if n > 0 {
			data = append(data, buf[:n]...)
		}
		if err != nil {
			return "", "", ""
		}
	}
}

func serveTwo(listener net.Listener) {
	for i := 0; i < 2; i++ { // the test client makes two connections, then is done
		conn, err := listener.Accept()
		if err != nil {
			return
		}
		fmt.Fprint(conn, route(readRequest(conn)))
		conn.Close()
	}
}

func ask(port int, raw string) string {
	conn, err := net.Dial("tcp", fmt.Sprintf("127.0.0.1:%d", port))
	if err != nil {
		log.Fatal(err)
	}
	defer conn.Close()
	fmt.Fprint(conn, raw)
	all, err := io.ReadAll(conn)
	if err != nil {
		log.Fatal(err)
	}
	return string(all)
}

func show(response string) {
	head, body, _ := strings.Cut(response, "\r\n\r\n")
	lines := strings.Split(head, "\r\n")
	fmt.Println(lines[0])
	for _, line := range lines {
		if strings.HasPrefix(line, "Content-Length:") {
			fmt.Println(line)
		}
	}
	fmt.Println(body)
}

func main() {
	listener, err := net.Listen("tcp", "127.0.0.1:0")
	if err != nil {
		log.Fatal(err)
	}
	defer listener.Close()
	go serveTwo(listener)
	port := listener.Addr().(*net.TCPAddr).Port

	show(ask(port, "GET /menu HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"))
	show(ask(port, "POST /orders HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Type: application/json\r\nContent-Length: 25\r\nConnection: close\r\n\r\n{\"dish\":\"jollof\",\"qty\":2}"))
	fmt.Println("ok: Content-Length counts bytes, not characters")
}
```

```text
HTTP/1.1 200 OK
Content-Length: 37
{"jollof":"₦1500","suya":"₦2000"}
HTTP/1.1 201 Created
Content-Length: 25
{"dish":"jollof","qty":2}
ok: Content-Length counts bytes, not characters
```

**Verified here:** `go run main.go` — checked with Go 1.26. Try declaring the menu length as a character count here: there is no character count to declare, which is the point.

## 4. Java

Java strings are UTF-16, so `body.length()` counts code units (33 for the menu) — the trap in its classic form. The fix is to encode first and count the array, as `respond` does, writing the head as ISO-8859-1 bytes (heads are ASCII in practice; ISO-8859-1 maps bytes one-to-one, the same trick as Python's `latin-1`) and the body bytes after them from one `ByteArrayOutputStream`. The JDK's built-in server, `com.sun.net.httpserver.HttpServer`, hands an `HttpExchange` to your handler with the request parsed and a `sendResponseHeaders(status, length)` call that writes the head for you — passing length `-1` means "no body", `0` means chunked, and a positive value is your byte count to get right.

Save as `Http1.java`, run with `javac -encoding UTF-8 Http1.java && java Http1` (the `-encoding UTF-8` matters: the source itself contains ₦):

```java
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

public final class Http1 {
    static final String MENU = "{\"jollof\":\"₦1500\",\"suya\":\"₦2000\"}";

    record Request(String method, String path, String body) {}

    static Request parseHead(String head, String body) {
        String[] lines = head.split("\r\n");
        String[] first = lines[0].split(" ");
        return new Request(first[0], first[1], body);
    }

    static Map<String, String> headersOf(String head) {
        Map<String, String> headers = new HashMap<>();
        String[] lines = head.split("\r\n");
        for (int i = 1; i < lines.length; i++) {
            int colon = lines[i].indexOf(':');
            headers.put(lines[i].substring(0, colon).trim().toLowerCase(),
                    lines[i].substring(colon + 1).trim());
        }
        return headers;
    }

    static byte[] respond(int status, String reason, String body) throws IOException {
        byte[] bodyBytes = body.getBytes(StandardCharsets.UTF_8);
        // body.length() would count characters; Content-Length needs bytes.
        String head = "HTTP/1.1 " + status + " " + reason + "\r\n"
                + "Content-Type: application/json\r\n"
                + "Content-Length: " + bodyBytes.length + "\r\n"
                + "Connection: close\r\n\r\n";
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        out.write(head.getBytes(StandardCharsets.ISO_8859_1));
        out.write(bodyBytes);
        return out.toByteArray();
    }

    static String extractDish(String body) {
        int start = body.indexOf("\"dish\":\"");
        if (start < 0) return null;
        start += "\"dish\":\"".length();
        int end = body.indexOf('"', start);
        return end < 0 ? null : body.substring(start, end);
    }

    static Integer extractQty(String body) {
        int start = body.indexOf("\"qty\":");
        if (start < 0) return null;
        start += "\"qty\":".length();
        int end = start;
        while (end < body.length() && Character.isDigit(body.charAt(end))) end++;
        if (end == start) return null;
        try {
            return Integer.parseInt(body.substring(start, end));
        } catch (NumberFormatException e) {
            return null;
        }
    }

    static byte[] route(Request req) throws IOException {
        if (req.method().equals("GET") && req.path().equals("/menu")) {
            return respond(200, "OK", MENU);
        }
        if (req.method().equals("POST") && req.path().equals("/orders")) {
            String dish = extractDish(req.body());
            Integer qty = extractQty(req.body());
            if (dish == null || qty == null) {
                return respond(400, "Bad Request", "{\"error\":\"body is not JSON\"}");
            }
            return respond(201, "Created", "{\"dish\":\"" + dish + "\",\"qty\":" + qty + "}");
        }
        return respond(404, "Not Found", "{\"error\":\"no such page\"}");
    }

    static int headEnd(byte[] data) {
        for (int i = 0; i + 3 < data.length; i++) {
            if (data[i] == '\r' && data[i + 1] == '\n' && data[i + 2] == '\r' && data[i + 3] == '\n') {
                return i;
            }
        }
        return -1;
    }

    static Request readRequest(Socket conn) throws IOException {
        ByteArrayOutputStream data = new ByteArrayOutputStream();
        byte[] buf = new byte[1024];
        for (;;) {
            byte[] all = data.toByteArray();
            int idx = headEnd(all);
            if (idx >= 0) {
                String head = new String(all, 0, idx, StandardCharsets.ISO_8859_1);
                int length = Integer.parseInt(headersOf(head).getOrDefault("content-length", "0"));
                if (all.length >= idx + 4 + length) {
                    String body = new String(all, idx + 4, length, StandardCharsets.UTF_8);
                    return parseHead(head, body);
                }
            }
            int n = conn.getInputStream().read(buf);
            if (n < 0) return new Request("", "", "");
            data.write(buf, 0, n);
        }
    }

    static void serveTwo(ServerSocket listener) {
        try {
            for (int i = 0; i < 2; i++) { // the test client makes two connections, then is done
                try (Socket conn = listener.accept()) {
                    conn.getOutputStream().write(route(readRequest(conn)));
                    conn.getOutputStream().flush();
                }
            }
        } catch (IOException ignored) {
            // The test client is finished.
        }
    }

    static String ask(int port, String raw) throws IOException {
        try (Socket client = new Socket(InetAddress.getLoopbackAddress(), port)) {
            client.getOutputStream().write(raw.getBytes(StandardCharsets.ISO_8859_1));
            client.getOutputStream().flush();
            ByteArrayOutputStream all = new ByteArrayOutputStream();
            byte[] buf = new byte[1024];
            int n;
            while ((n = client.getInputStream().read(buf)) >= 0) {
                all.write(buf, 0, n);
            }
            return all.toString(StandardCharsets.UTF_8);
        }
    }

    static void show(String response) {
        int split = response.indexOf("\r\n\r\n");
        String head = response.substring(0, split);
        String body = response.substring(split + 4);
        String[] lines = head.split("\r\n");
        System.out.println(lines[0]);
        for (String line : lines) {
            if (line.startsWith("Content-Length:")) System.out.println(line);
        }
        System.out.println(body);
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket listener = new ServerSocket(0, 5, InetAddress.getLoopbackAddress())) {
            int port = listener.getLocalPort();
            Thread server = new Thread(() -> serveTwo(listener));
            server.start();

            show(ask(port, "GET /menu HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"));
            show(ask(port, "POST /orders HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Type: application/json\r\n"
                    + "Content-Length: 25\r\nConnection: close\r\n\r\n{\"dish\":\"jollof\",\"qty\":2}"));
            server.join(2000);
            System.out.println("ok: Content-Length counts bytes, not characters");
        }
    }
}
```

```text
HTTP/1.1 200 OK
Content-Length: 37
{"jollof":"₦1500","suya":"₦2000"}
HTTP/1.1 201 Created
Content-Length: 25
{"dish":"jollof","qty":2}
ok: Content-Length counts bytes, not characters
```

**Verified here:** `javac -encoding UTF-8 Http1.java && java Http1` — checked with Java 21.0.13.

## 5. Rust

A Rust `String` is UTF-8 bytes with a validity guarantee, so `body.len()` is the byte count and the trap is again mostly absent — what Rust adds instead is ownership of the buffer: head bytes are decoded with `String::from_utf8_lossy`, the body slice is only taken once `data.len()` covers `idx + 4 + length`, and indexing a `String` by a byte offset that lands mid-character would panic, which is why the code slices the `Vec<u8>` first and decodes second. There is no HTTP server in the standard library, and that is honest to the language's design: `TcpListener` plus a hand parser is a real (if minimal) Rust program, while production Rust uses `hyper` or Axum, which run their parser on exactly this listener shape.

Save as `main.rs`, run with `rustc main.rs -o main && ./main`:

```rust
use std::collections::HashMap;
use std::io::{Read, Write};
use std::net::{TcpListener, TcpStream};
use std::thread;

const MENU: &str = "{\"jollof\":\"₦1500\",\"suya\":\"₦2000\"}";

fn parse_head(head: &str) -> (String, String, HashMap<String, String>) {
    let mut lines = head.split("\r\n");
    let first = lines.next().unwrap_or_default();
    let mut words = first.splitn(3, ' ');
    let method = words.next().unwrap_or_default().to_string();
    let path = words.next().unwrap_or_default().to_string();
    let mut headers = HashMap::new();
    for line in lines {
        if let Some((name, value)) = line.split_once(':') {
            headers.insert(name.trim().to_lowercase(), value.trim().to_string());
        }
    }
    (method, path, headers)
}

fn respond(status: u16, reason: &str, body: &str) -> String {
    // body.len() is already a byte count in Rust: a String is UTF-8 bytes.
    format!(
        "HTTP/1.1 {status} {reason}\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
        body.len()
    )
}

fn extract_dish(body: &str) -> Option<String> {
    let start = body.find("\"dish\":\"")? + "\"dish\":\"".len();
    let end = body[start..].find('"')? + start;
    Some(body[start..end].to_string())
}

fn extract_qty(body: &str) -> Option<i64> {
    let start = body.find("\"qty\":")? + "\"qty\":".len();
    let end = body[start..]
        .find(|c: char| !c.is_ascii_digit())
        .map(|i| i + start)
        .unwrap_or(body.len());
    body[start..end].parse().ok()
}

fn route(method: &str, path: &str, body: &str) -> String {
    if method == "GET" && path == "/menu" {
        return respond(200, "OK", MENU);
    }
    if method == "POST" && path == "/orders" {
        return match (extract_dish(body), extract_qty(body)) {
            (Some(dish), Some(qty)) => {
                respond(201, "Created", &format!("{{\"dish\":\"{dish}\",\"qty\":{qty}}}"))
            }
            _ => respond(400, "Bad Request", "{\"error\":\"body is not JSON\"}"),
        };
    }
    respond(404, "Not Found", "{\"error\":\"no such page\"}")
}

fn head_end(data: &[u8]) -> Option<usize> {
    data.windows(4).position(|w| w == b"\r\n\r\n")
}

fn read_request(stream: &mut TcpStream) -> (String, String, String) {
    let mut data: Vec<u8> = Vec::new();
    let mut buf = [0u8; 1024];
    loop {
        if let Some(idx) = head_end(&data) {
            let head = String::from_utf8_lossy(&data[..idx]).into_owned();
            let (method, path, headers) = parse_head(&head);
            let length: usize = headers.get("content-length").and_then(|v| v.parse().ok()).unwrap_or(0);
            if data.len() >= idx + 4 + length {
                let body = String::from_utf8_lossy(&data[idx + 4..idx + 4 + length]).into_owned();
                return (method, path, body);
            }
        }
        match stream.read(&mut buf) {
            Ok(0) | Err(_) => return (String::new(), String::new(), String::new()),
            Ok(n) => data.extend_from_slice(&buf[..n]),
        }
    }
}

fn serve_two(listener: TcpListener) {
    for _ in 0..2 {
        // the test client makes two connections, then is done
        let Ok((mut stream, _addr)) = listener.accept() else {
            return;
        };
        let (method, path, body) = read_request(&mut stream);
        let _ = stream.write_all(route(&method, &path, &body).as_bytes());
    }
}

fn ask(addr: std::net::SocketAddr, raw: &str) -> String {
    let mut client = TcpStream::connect(addr).expect("connect");
    client.write_all(raw.as_bytes()).expect("write");
    let mut all = Vec::new();
    client.read_to_end(&mut all).expect("read response");
    String::from_utf8_lossy(&all).into_owned()
}

fn show(response: &str) {
    let (head, body) = response.split_once("\r\n\r\n").unwrap_or((response, ""));
    let mut lines = head.lines();
    println!("{}", lines.next().unwrap_or_default());
    if let Some(line) = head.lines().find(|l| l.starts_with("Content-Length:")) {
        println!("{line}");
    }
    println!("{body}");
}

fn main() {
    let listener = TcpListener::bind("127.0.0.1:0").expect("bind");
    let addr = listener.local_addr().expect("local addr");
    thread::spawn(move || serve_two(listener));

    show(&ask(addr, "GET /menu HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"));
    show(&ask(
        addr,
        "POST /orders HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Type: application/json\r\nContent-Length: 25\r\nConnection: close\r\n\r\n{\"dish\":\"jollof\",\"qty\":2}",
    ));
    println!("ok: Content-Length counts bytes, not characters");
}
```

```text
HTTP/1.1 200 OK
Content-Length: 37
{"jollof":"₦1500","suya":"₦2000"}
HTTP/1.1 201 Created
Content-Length: 25
{"dish":"jollof","qty":2}
ok: Content-Length counts bytes, not characters
```

**Verified here:** `rustc main.rs -o main && ./main` — checked with Rust 1.96.0.

## 6. C#

A C# `string` is UTF-16 code units like Java's, so `body.Length` is the trap (33 for the menu), and the fix is the same shape: encode with `Encoding.UTF8`, count the bytes, then write head bytes and body bytes to the `NetworkStream` separately, as `Respond` does. The head is decoded with `Encoding.Latin1` for the same one-to-one-byte reason as Java's ISO-8859-1. Production C# does none of this by hand: ASP.NET Core's Kestrel server parses the head, and your handler writes to a response body stream while the framework owns the status line and headers — `HttpListener` is the built-in lower-level alternative.

Save as `Program.cs` (any modern .NET project: `dotnet new console`, replace its `Program.cs`, then `dotnet run`). The source contains ₦, so save the file as UTF-8:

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
    const string Menu = "{\"jollof\":\"₦1500\",\"suya\":\"₦2000\"}";

    static Dictionary<string, string> ParseHeaders(string head)
    {
        var headers = new Dictionary<string, string>();
        string[] lines = head.Split(new[] { "\r\n" }, StringSplitOptions.None);
        for (int i = 1; i < lines.Length; i++)
        {
            int colon = lines[i].IndexOf(':');
            headers[lines[i].Substring(0, colon).Trim().ToLowerInvariant()] =
                lines[i].Substring(colon + 1).Trim();
        }
        return headers;
    }

    static void Respond(NetworkStream stream, int status, string reason, string body)
    {
        byte[] bodyBytes = Encoding.UTF8.GetBytes(body);
        // body.Length would count characters; Content-Length needs bytes.
        string head = $"HTTP/1.1 {status} {reason}\r\n"
            + "Content-Type: application/json\r\n"
            + $"Content-Length: {bodyBytes.Length}\r\n"
            + "Connection: close\r\n\r\n";
        byte[] headBytes = Encoding.ASCII.GetBytes(head);
        stream.Write(headBytes, 0, headBytes.Length);
        stream.Write(bodyBytes, 0, bodyBytes.Length);
        stream.Flush();
    }

    static string? ExtractDish(string body)
    {
        int start = body.IndexOf("\"dish\":\"", StringComparison.Ordinal);
        if (start < 0) return null;
        start += "\"dish\":\"".Length;
        int end = body.IndexOf('"', start);
        return end < 0 ? null : body.Substring(start, end - start);
    }

    static int? ExtractQty(string body)
    {
        int start = body.IndexOf("\"qty\":", StringComparison.Ordinal);
        if (start < 0) return null;
        start += "\"qty\":".Length;
        int end = start;
        while (end < body.Length && char.IsDigit(body[end])) end++;
        if (end == start) return null;
        return int.Parse(body.Substring(start, end - start));
    }

    static void Route(NetworkStream stream, string method, string path, string body)
    {
        if (method == "GET" && path == "/menu")
        {
            Respond(stream, 200, "OK", Menu);
        }
        else if (method == "POST" && path == "/orders")
        {
            string? dish = ExtractDish(body);
            int? qty = ExtractQty(body);
            if (dish == null || qty == null)
            {
                Respond(stream, 400, "Bad Request", "{\"error\":\"body is not JSON\"}");
            }
            else
            {
                Respond(stream, 201, "Created", $"{{\"dish\":\"{dish}\",\"qty\":{qty}}}");
            }
        }
        else
        {
            Respond(stream, 404, "Not Found", "{\"error\":\"no such page\"}");
        }
    }

    static int HeadEnd(List<byte> data)
    {
        for (int i = 0; i + 3 < data.Count; i++)
        {
            if (data[i] == (byte)'\r' && data[i + 1] == (byte)'\n'
                && data[i + 2] == (byte)'\r' && data[i + 3] == (byte)'\n')
            {
                return i;
            }
        }
        return -1;
    }

    static (string, string, string) ReadRequest(NetworkStream stream)
    {
        var data = new List<byte>();
        byte[] buf = new byte[1024];
        for (;;)
        {
            int idx = HeadEnd(data);
            if (idx >= 0)
            {
                byte[] all = data.ToArray();
                string head = Encoding.Latin1.GetString(all, 0, idx);
                int length = 0;
                if (ParseHeaders(head).TryGetValue("content-length", out string? raw))
                {
                    length = int.Parse(raw);
                }
                if (all.Length >= idx + 4 + length)
                {
                    string[] first = head.Split(new[] { "\r\n" }, StringSplitOptions.None)[0].Split(' ');
                    string body = Encoding.UTF8.GetString(all, idx + 4, length);
                    return (first[0], first[1], body);
                }
            }
            int n = stream.Read(buf, 0, buf.Length);
            if (n <= 0) return ("", "", "");
            for (int i = 0; i < n; i++) data.Add(buf[i]);
        }
    }

    static void ServeTwo(TcpListener listener)
    {
        try
        {
            for (int i = 0; i < 2; i++) // the test client makes two connections, then is done
            {
                using TcpClient conn = listener.AcceptTcpClient();
                NetworkStream stream = conn.GetStream();
                var (method, path, body) = ReadRequest(stream);
                Route(stream, method, path, body);
            }
        }
        catch (IOException)
        {
            // The test client is finished.
        }
    }

    static string Ask(int port, string raw)
    {
        using var client = new TcpClient();
        client.Connect(IPAddress.Loopback, port);
        NetworkStream stream = client.GetStream();
        byte[] request = Encoding.ASCII.GetBytes(raw);
        stream.Write(request, 0, request.Length);
        using var all = new MemoryStream();
        byte[] buf = new byte[1024];
        int n;
        while ((n = stream.Read(buf, 0, buf.Length)) > 0)
        {
            all.Write(buf, 0, n);
        }
        return Encoding.UTF8.GetString(all.ToArray());
    }

    static void Show(string response)
    {
        int split = response.IndexOf("\r\n\r\n", StringComparison.Ordinal);
        string head = response.Substring(0, split);
        string body = response.Substring(split + 4);
        string[] lines = head.Split(new[] { "\r\n" }, StringSplitOptions.None);
        Console.WriteLine(lines[0]);
        foreach (string line in lines)
        {
            if (line.StartsWith("Content-Length:", StringComparison.Ordinal))
            {
                Console.WriteLine(line);
            }
        }
        Console.WriteLine(body);
    }

    static void Main()
    {
        var listener = new TcpListener(IPAddress.Loopback, 0);
        listener.Start();
        try
        {
            int port = ((IPEndPoint)listener.LocalEndpoint).Port;
            var server = new Thread(() => ServeTwo(listener));
            server.Start();

            Show(Ask(port, "GET /menu HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"));
            Show(Ask(port, "POST /orders HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Type: application/json\r\n"
                + "Content-Length: 25\r\nConnection: close\r\n\r\n{\"dish\":\"jollof\",\"qty\":2}"));
            server.Join();
            Console.WriteLine("ok: Content-Length counts bytes, not characters");
        }
        finally
        {
            listener.Stop();
        }
    }
}
```

```text
HTTP/1.1 200 OK
Content-Length: 37
{"jollof":"₦1500","suya":"₦2000"}
HTTP/1.1 201 Created
Content-Length: 25
{"dish":"jollof","qty":2}
ok: Content-Length counts bytes, not characters
```

**Not run here:** no .NET SDK is installed on the machine this companion was checked on (`dotnet` is not found), so this example is shown unrun and the block above is its expected output, not a captured one. The byte count it relies on — 37 bytes for that menu body — is the same number the four verified examples above actually printed.

## Why there is no C section

A C version is possible — `strstr` for the blank line, `atoi` for `Content-Length`, and `strlen` would even give the right byte count, since C strings are bytes. What it would teach, though, is hand-managed buffers, manual bounds and string termination, with the HTTP idea as a passenger; the standard library has no HTTP server and no safe string type to parse with. That is a C strings lesson wearing an HTTP costume, so C is left out here deliberately — contrast [[backend/02-networking-and-protocols/01-tcp-ip-1/in-other-languages|TCP/IP 1 in Other Languages]], where C is the home ground because the socket calls themselves are the lesson.

## Check your understanding

1. The menu body `{"jollof":"₦1500","suya":"₦2000"}` is 33 characters. What `Content-Length` must a server send, and what would Java's `body.length()` swap in wrongly?
2. In Go and Rust, why is there no equivalent bug to make?
3. A request head has arrived but only 10 of its 25 body bytes have. What does each server above do next?
4. Why does the Python and C# code decode the head with a one-to-one byte encoding instead of UTF-8?
5. Your server is hand-rolled like these. A client sends a 2 GB body slowly. Which missing piece from the main lesson is this, and where does it live in the real servers named in §1?

<details>
<summary>Answers — after your attempt</summary>

1. 37 bytes (each ₦ is 3 bytes, not 1: 33 characters' worth of ASCII plus 2 extra bytes per naira sign). Java's `length()` would give 33, the client would stop two bytes early, and the last naira sign would arrive truncated.
2. Their strings are UTF-8 byte arrays, so `len`/`body.len()` already counts bytes. The character count is a different, harder-to-reach function (`utf8.RuneCountInString`, `chars().count()`), so nobody writes it by accident in a length header.
3. It waits — keeps reading — until the remaining bytes arrive (or its timeout fires). Treating the partial body as complete would act on half an order.
4. The head is line structure, not text to display: headers are ASCII, and a one-to-one encoding (Latin-1) guarantees every byte survives the decode unchanged, so splitting and lower-casing names cannot be corrupted by a multi-byte sequence. The body, which is real text, is decoded as UTF-8.
5. The missing limits (and timeouts) from the main lesson. In the real servers they are built in: `net/http` caps headers and lets you bound body reads, Kestrel and the Java server equivalents have their own header and request limits, and frameworks expose body-size settings — the hand-rolled server has none of them unless you write them.

</details>

## Practice — independent task

**In the language you'd most like to use after TypeScript:** rebuild this tiny HTTP server from memory — parse a head, route `GET /menu` and `POST /orders`, answer with a correct status line and `Content-Length` — using the menu body with the ₦ prices. Then change the menu to a price with a character outside the Basic Multilingual Plane (for example an emoji, which is 4 bytes in UTF-8 and 2 UTF-16 units) and check your byte count again with a raw client (`nc`, or a socket in your own test).

**Done when:** `curl` (or your raw client) reads the whole body correctly for both prices, and you can say what number your language's obvious length call would have sent, and why it was wrong.

## Before moving on

You can read and write HTTP's wire shape by hand in your language, and you know which ruler your strings use.

**Recap.** HTTP/1.1 is lines, a blank line, and a counted body, on the byte stream from TCP/IP 2. The head ends at `\r\n\r\n`; the body ends after `Content-Length` *bytes*. Go and Rust count bytes natively; Python, Java, C# and TypeScript count characters or code units, so encode first and count the bytes. Real servers — `net/http`, Kestrel, hyper/Axum, `http.server` and the frameworks above them — do the parse and the counting for you.

**Next.** Back to the course: [[backend/02-networking-and-protocols/04-http-internals-2/index|HTTP Internals 2: keep-alive, chunked bodies, HTTP/2 and HTTP/3]] — and its companion in other languages is [[backend/02-networking-and-protocols/04-http-internals-2/in-other-languages|HTTP Internals 2 in Other Languages]], written.

## Related
- [[backend/02-networking-and-protocols/03-http-internals-1/index|HTTP Internals 1]] — the main lesson
- [[backend/02-networking-and-protocols/04-http-internals-2/in-other-languages|HTTP Internals 2 in Other Languages]] — keeping the connection, and bodies of unknown length
- [[networking/11-http-evolution/index|Networking: HTTP and Its Evolution]] — the full history and every version
- [[backend/01-foundations/02-http-servers/index|HTTP Servers]] — routing and middleware, the layer above what you built here
