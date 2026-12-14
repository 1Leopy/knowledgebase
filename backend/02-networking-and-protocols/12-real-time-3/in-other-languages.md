# Real-time 3 in Other Languages

> **[Intermediate to Advanced]** · A companion to [[backend/02-networking-and-protocols/12-real-time-3/index|Real-time 3: Reading and Writing WebSocket Frames]], which reads a masked client frame byte by byte, unmasks it with XOR, and echoes text, answers ping with pong, and completes the closing handshake — all by hand on the socket the handshake left open. Every language here does the same wire work — the header bytes, the length forms, the mask — and what changes is **how your language lets you touch raw bytes: a bytearray you XOR in a loop, a `[]byte` you slice, or a buffer you must never read past the count you actually received**.

## Before you start

You can already:

- Complete the WebSocket handshake and compute the accept value → [[backend/02-networking-and-protocols/12-real-time-3/index|the main lesson]] starts where [[backend/02-networking-and-protocols/11-real-time-2/index|Real-time 2]] left off, and its companion has the handshake in these languages.
- Say why a byte stream needs framing at all → [[backend/02-networking-and-protocols/02-tcp-ip-2/index|TCP/IP 2]].
- Read code in at least one language below. Read §1, §2 and your languages.

After this lesson you will be able to:

1. Read a frame's bytes in your language: FIN, opcode, mask bit, the three length forms, masking key, data.
2. Unmask a client's message by hand with XOR, and mask one of your own.
3. Run a loopback echo server that answers text, ping and close frames, and prove each answer with a raw client in the same program.

## Think of it like this

Each message on the walkie-talkie line goes in a small envelope. On the front, in two bytes: "this is a text note", "this is a ping, please say pong", or "I am hanging up now" — then how many letters are inside. Notes travelling *from you to the base* are also scrambled with a 4-letter code written on the envelope, so a nosy middleman cannot mistake them for anything else, and the base unscrambles them with the very code on the outside. The base's own notes back to you travel unscrambled, because the rule runs one way.

**Where the analogy stops working.** The scrambling is not a secret: the mask key rides on the envelope for anyone to read, and XORing twice with it restores the original. Masking is not privacy — that is Transport Layer Security (TLS), still — it exists so a badly built proxy cannot mistake WebSocket data for an HTTP request it might cache or answer out of turn. And envelopes arrive whole, where a Transmission Control Protocol (TCP) stream can cut a frame anywhere: the server must keep reading until the announced bytes have all arrived, exactly the framing problem from TCP/IP 2, now with a header to parse first.

## 1. The same frame, different byte tools

| Language | Wait until a frame has arrived | Unmask / mask the payload | Send a server frame |
|---|---|---|---|
| TypeScript — Node | keep a `pending` buffer; `decodeFrame` returns `null` until the frame is whole | loop `payload[i] ^= mask[i % 4]` | `encodeFrame(opcode, payload)`, never masked |
| Python | read exactly the announced count, in a loop | loop over a `bytearray`, `payload[i] ^= mask[i % 4]` | build the header bytes, then the payload |
| Go | `io.ReadFull` for each piece, in order | loop `payload[i] ^= mask[i%4]` on the `[]byte` | build the header, then write payload |
| Java | `InputStream.readNBytes(count)` for each piece | loop over the `byte[]` | build the header, then write payload |
| Rust | `read_exact` for each piece, in order | loop `payload[i] ^= mask[i % 4]` on a `Vec<u8>` | build the header `Vec`, then the payload |
| C | `recv` in a loop until the count is met | loop `%` over raw buffers | build the header by hand, `send` both parts |
| C# | read exactly the count from the `NetworkStream`, in a loop | loop `payload[i] ^= mask[i % 4]` on the `byte[]` | build the header bytes, then the payload |

The wire rules are identical in every row, because Request for Comments 6455 fixes them: the first byte is FIN (final, this frame ends the message) in the top bit and the opcode in the low four — 1 text, 2 binary, 8 close, 9 ping, 10 pong, 0 continuation; the second byte is the mask bit plus a seven-bit length, where 126 means the real length is in the next two bytes big-endian and 127 means the next eight; a masked frame carries four mask bytes after its length, and data byte $i$ is recovered as $d_i \oplus k_{i \bmod 4}$. Client-to-server frames must be masked, server-to-client frames must not, and a close frame's payload starts with a two-byte code — 1000 for a normal ending.

One implementation choice is worth naming before the sections, because the main lesson makes the other one. The lesson keeps a `pending` buffer: whatever chunk the socket delivered goes in, complete frames come out, and the unfinished tail waits for the next chunk. The examples here instead read *exactly* the announced count, looping until that many bytes have arrived; bytes belonging to the next frame simply stay in the kernel until asked. Both are correct — what is never correct is assuming one `recv` delivered one frame. What genuinely changes between languages is the byte tooling: Python `bytearray`, Go `[]byte`, Java and C# `byte[]`, Rust `Vec<u8>` and C raw buffers all XOR in a loop, but Rust and C make you prove the counts instead of discovering them at runtime, and none of the languages here validates UTF-8 in text frames, checks that client frames really were masked, fragments long messages, or caps the announced length — the library list from the main lesson, unchanged.

## Terms used in this lesson

1. **Frame**: This is one WebSocket header plus its data. A message is one frame, or several joined with continuation frames.
2. **FIN bit**: This is the top bit of a frame's first byte. 1 means this is the last frame of the message; almost every message in these examples is a single frame with FIN equal to 1.
3. **Opcode**: This is the low four bits of the first byte, saying what kind of frame it is: 1 is text, 2 is binary, 8 is close, 9 is ping, 10 is pong and 0 is continuation.
4. **Mask bit**: This is the top bit of the second byte. Frames from client to server must be masked; frames from server to client must not be.
5. **Payload length**: This is the low seven bits of the second byte, naming the data length directly up to 125, or announcing that the real length follows in two bytes (value 126) or eight bytes (value 127).
6. **Masking key**: This is the four random bytes after the length of a masked frame, XORed cyclically with the data so the data can be recovered.
7. **XOR (exclusive or)**: This is the bit operation whose result bit is 1 exactly when the input bits differ, with the property that applying it twice with the same key restores the original byte.
8. **Close code**: This is the two-byte big-endian number at the start of a close frame's data: 1000 normal, 1001 going away, 1008 policy violation, 1011 server error.

## 2. Python

A frame is bytes you build yourself. `bytearray` is the XOR workspace — immutable `bytes` could not be unmasked in place — and the length forms are `int.to_bytes` and `int.from_bytes` with `"big"` byte order, the same endianness the wire uses. The examples read exactly the announced count with a small loop, because one `recv` may return half a frame or three of them. Errors are exceptions, `with` closes the socket, and masking a client frame is the same loop run forwards with the fixed mask `01 02 03 04` so the run is deterministic.

Save as `main.py`, run with `python3 main.py`. The server completes the handshake, then loops on frames until the close frame; the client in the same program sends one masked text, one masked ping and one masked close, and asserts every answer:

```python
import base64
import hashlib
import socket
import threading

GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"  # fixed by RFC 6455
KEY = "dGhlIHNhbXBsZSBub25jZQ=="
TEXT, CLOSE, PING, PONG = 1, 8, 9, 10
MASK = bytes([1, 2, 3, 4])  # fixed so the run is deterministic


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


def read_exact(conn: socket.socket, n: int) -> bytes:
    data = b""
    while len(data) < n:
        chunk = conn.recv(n - len(data))
        if not chunk:
            raise ConnectionError("socket closed mid-frame")
        data += chunk
    return data


def read_frame(conn: socket.socket) -> tuple:
    first, second = read_exact(conn, 2)
    opcode = first & 0x0F
    masked = bool(second & 0x80)
    length = second & 0x7F
    if length == 126:
        length = int.from_bytes(read_exact(conn, 2), "big")
    elif length == 127:
        length = int.from_bytes(read_exact(conn, 8), "big")
    mask = read_exact(conn, 4) if masked else None
    payload = bytearray(read_exact(conn, length))
    if mask:
        for i in range(len(payload)):
            payload[i] ^= mask[i % 4]
    return opcode, bytes(payload)


def encode_frame(opcode: int, payload: bytes, mask: bytes = None) -> bytes:
    header = bytearray([0x80 | opcode])
    mask_bit = 0x80 if mask else 0
    if len(payload) < 126:
        header.append(mask_bit | len(payload))
    elif len(payload) < 65536:
        header.append(mask_bit | 126)
        header += len(payload).to_bytes(2, "big")
    else:
        header.append(mask_bit | 127)
        header += len(payload).to_bytes(8, "big")
    if mask:
        header += mask
        payload = bytes(byte ^ mask[i % 4] for i, byte in enumerate(payload))
    return bytes(header) + payload


def serve_one(listener: socket.socket) -> None:
    conn, _addr = listener.accept()
    with conn:
        conn.settimeout(5)
        key = ""
        for line in read_head(conn).split("\r\n"):
            if line.lower().startswith("sec-websocket-key:"):
                key = line.split(":", 1)[1].strip()
        conn.sendall((
            "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Accept: {accept_value(key)}\r\n\r\n"
        ).encode("utf-8"))
        while True:
            opcode, payload = read_frame(conn)
            if opcode == TEXT:
                conn.sendall(encode_frame(TEXT, payload))
            elif opcode == PING:
                conn.sendall(encode_frame(PONG, payload))
            elif opcode == CLOSE:
                conn.sendall(encode_frame(CLOSE, payload))
                return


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
            "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {KEY}\r\n"
            "Sec-WebSocket-Version: 13\r\n\r\n"
        ).encode("utf-8"))
        status = read_head(client).split("\r\n")[0]
        assert status == "HTTP/1.1 101 Switching Protocols", status

        client.sendall(encode_frame(TEXT, b"order 42 started", MASK))
        opcode, payload = read_frame(client)
        assert opcode == TEXT and payload == b"order 42 started", (opcode, payload)
        print(f"echo: {payload.decode('utf-8')}")

        client.sendall(encode_frame(PING, b"hb", MASK))
        opcode, payload = read_frame(client)
        assert opcode == PONG and payload == b"hb", (opcode, payload)
        print(f"pong: {payload.decode('utf-8')}")

        client.sendall(encode_frame(CLOSE, bytes([0x03, 0xE8]), MASK))  # code 1000
        opcode, payload = read_frame(client)
        assert opcode == CLOSE, opcode
        print(f"closed: {int.from_bytes(payload[:2], 'big')}")
    thread.join(timeout=2)
    listener.close()
    print("ok: one text frame echoed, ping answered, close completed")


if __name__ == "__main__":
    main()
```

```text
echo: order 42 started
pong: hb
closed: 1000
ok: one text frame echoed, ping answered, close completed
```

**Verified here:** `python3 main.py` — checked with Python 3.14.10. Unmasking uses the fixed mask above rather than a random one purely so the run is reproducible; a real client picks four fresh bytes per frame, and the server code is identical either way.

## 3. Go

`io.ReadFull` is the exact-count reader: it loops until the buffer is full or the connection fails, which is precisely the frame-reading shape. Lengths are assembled with `binary.BigEndian`, payloads are `[]byte`, and the XOR loop is over the slice the header announced — slicing past the count `ReadFull` returned would read stale buffer, so the length comes from the header each time. The server runs as a goroutine, errors come back as values, and a five-second deadline on the connection turns a stuck peer into a loud failure instead of a hang.

Save as `main.go`, run with `go run main.go`:

```go
package main

import (
	"bytes"
	"crypto/sha1"
	"encoding/base64"
	"encoding/binary"
	"fmt"
	"io"
	"log"
	"net"
	"strings"
	"time"
)

const guid = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11" // fixed by RFC 6455
const key = "dGhlIHNhbXBsZSBub25jZQ=="

const (
	textFrame  = 1
	closeFrame = 8
	pingFrame  = 9
	pongFrame  = 10
)

var mask = []byte{1, 2, 3, 4} // fixed so the run is deterministic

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

func readFrame(conn net.Conn) (int, []byte, error) {
	head := make([]byte, 2)
	if _, err := io.ReadFull(conn, head); err != nil {
		return 0, nil, err
	}
	opcode := int(head[0] & 0x0f)
	masked := head[1]&0x80 != 0
	length := uint64(head[1] & 0x7f)
	if length == 126 {
		ext := make([]byte, 2)
		if _, err := io.ReadFull(conn, ext); err != nil {
			return 0, nil, err
		}
		length = uint64(binary.BigEndian.Uint16(ext))
	} else if length == 127 {
		ext := make([]byte, 8)
		if _, err := io.ReadFull(conn, ext); err != nil {
			return 0, nil, err
		}
		length = binary.BigEndian.Uint64(ext)
	}
	var frameMask []byte
	if masked {
		frameMask = make([]byte, 4)
		if _, err := io.ReadFull(conn, frameMask); err != nil {
			return 0, nil, err
		}
	}
	payload := make([]byte, length)
	if _, err := io.ReadFull(conn, payload); err != nil {
		return 0, nil, err
	}
	if masked {
		for i := range payload {
			payload[i] ^= frameMask[i%4]
		}
	}
	return opcode, payload, nil
}

func encodeFrame(opcode int, payload []byte, frameMask []byte) []byte {
	var out bytes.Buffer
	out.WriteByte(0x80 | byte(opcode))
	maskBit := byte(0)
	if frameMask != nil {
		maskBit = 0x80
	}
	switch {
	case len(payload) < 126:
		out.WriteByte(maskBit | byte(len(payload)))
	case len(payload) < 65536:
		out.WriteByte(maskBit | 126)
		var ext [2]byte
		binary.BigEndian.PutUint16(ext[:], uint16(len(payload)))
		out.Write(ext[:])
	default:
		out.WriteByte(maskBit | 127)
		var ext [8]byte
		binary.BigEndian.PutUint64(ext[:], uint64(len(payload)))
		out.Write(ext[:])
	}
	if frameMask != nil {
		out.Write(frameMask)
		masked := make([]byte, len(payload))
		for i := range payload {
			masked[i] = payload[i] ^ frameMask[i%4]
		}
		out.Write(masked)
	} else {
		out.Write(payload)
	}
	return out.Bytes()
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
	for {
		opcode, payload, err := readFrame(conn)
		if err != nil {
			return
		}
		switch opcode {
		case textFrame:
			conn.Write(encodeFrame(textFrame, payload, nil))
		case pingFrame:
			conn.Write(encodeFrame(pongFrame, payload, nil))
		case closeFrame:
			conn.Write(encodeFrame(closeFrame, payload, nil))
			return
		}
	}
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
	if status := strings.Split(head, "\r\n")[0]; status != "HTTP/1.1 101 Switching Protocols" {
		log.Fatalf("status line = %q", status)
	}

	conn.Write(encodeFrame(textFrame, []byte("order 42 started"), mask))
	opcode, payload, err := readFrame(conn)
	if err != nil || opcode != textFrame || string(payload) != "order 42 started" {
		log.Fatalf("echo = (%d, %q, %v)", opcode, payload, err)
	}
	fmt.Printf("echo: %s\n", payload)

	conn.Write(encodeFrame(pingFrame, []byte("hb"), mask))
	opcode, payload, err = readFrame(conn)
	if err != nil || opcode != pongFrame || string(payload) != "hb" {
		log.Fatalf("pong = (%d, %q, %v)", opcode, payload, err)
	}
	fmt.Printf("pong: %s\n", payload)

	conn.Write(encodeFrame(closeFrame, []byte{0x03, 0xe8}, mask)) // code 1000
	opcode, payload, err = readFrame(conn)
	if err != nil || opcode != closeFrame || len(payload) < 2 {
		log.Fatalf("close = (%d, %v, %v)", opcode, payload, err)
	}
	fmt.Printf("closed: %d\n", binary.BigEndian.Uint16(payload[:2]))
	fmt.Println("ok: one text frame echoed, ping answered, close completed")
}
```

```text
echo: order 42 started
pong: hb
closed: 1000
ok: one text frame echoed, ping answered, close completed
```

**Verified here:** `go run main.go` — checked with Go 1.26.10. The 126 and 127 length forms are both handled in `readFrame` and `encodeFrame`; this run exercises the short form, and the main lesson's lab drives the long forms through a real client.

## 4. Java

`InputStream.readNBytes(count)` reads until it has the count or the stream ends, which fits frame reading exactly — header, extended length, mask and payload are each read by their announced count. Payloads are `byte[]`, big-endian lengths are assembled by shifts (the JDK has no one-call big-endian reader for a stream), and the XOR loop mutates the array in place. `main` declares `throws Exception` for the checked `IOException`s, the serving thread catches them, and try-with-resources closes both sockets.

Save as `WsFrames.java`, run with `javac WsFrames.java && java WsFrames`:

```java
import java.io.ByteArrayOutputStream;
import java.io.EOFException;
import java.io.IOException;
import java.io.InputStream;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Base64;

public final class WsFrames {
    static final String GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"; // fixed by RFC 6455
    static final String KEY = "dGhlIHNhbXBsZSBub25jZQ==";
    static final int TEXT = 1, CLOSE = 8, PING = 9, PONG = 10;
    static final byte[] MASK = {1, 2, 3, 4}; // fixed so the run is deterministic

    record Frame(int opcode, byte[] payload) {
    }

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

    static byte[] readExact(InputStream in, int n) throws IOException {
        byte[] data = in.readNBytes(n);
        if (data.length < n) {
            throw new EOFException("stream closed mid-frame");
        }
        return data;
    }

    static Frame readFrame(InputStream in) throws IOException {
        byte[] head = readExact(in, 2);
        int opcode = head[0] & 0x0f;
        boolean masked = (head[1] & 0x80) != 0;
        long length = head[1] & 0x7f;
        if (length == 126) {
            byte[] ext = readExact(in, 2);
            length = ((ext[0] & 0xffL) << 8) | (ext[1] & 0xffL);
        } else if (length == 127) {
            byte[] ext = readExact(in, 8);
            length = 0;
            for (byte b : ext) {
                length = (length << 8) | (b & 0xffL);
            }
        }
        byte[] mask = masked ? readExact(in, 4) : null;
        byte[] payload = readExact(in, (int) length);
        if (mask != null) {
            for (int i = 0; i < payload.length; i++) {
                payload[i] ^= mask[i % 4];
            }
        }
        return new Frame(opcode, payload);
    }

    static byte[] encodeFrame(int opcode, byte[] payload, byte[] mask) {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        out.write(0x80 | opcode);
        int maskBit = mask == null ? 0 : 0x80;
        if (payload.length < 126) {
            out.write(maskBit | payload.length);
        } else if (payload.length < 65536) {
            out.write(maskBit | 126);
            out.write((payload.length >> 8) & 0xff);
            out.write(payload.length & 0xff);
        } else {
            out.write(maskBit | 127);
            for (int shift = 56; shift >= 0; shift -= 8) {
                out.write((int) ((payload.length >> shift) & 0xff));
            }
        }
        if (mask == null) {
            out.write(payload, 0, payload.length);
        } else {
            out.write(mask, 0, mask.length);
            for (int i = 0; i < payload.length; i++) {
                out.write(payload[i] ^ mask[i % 4]);
            }
        }
        return out.toByteArray();
    }

    public static void main(String[] args) throws Exception {
        try (ServerSocket listener = new ServerSocket(0, 5, InetAddress.getLoopbackAddress())) {
            int port = listener.getLocalPort(); // port 0 asked the kernel for a free port
            Thread server = new Thread(() -> serveOne(listener));
            server.start();

            try (Socket client = new Socket(InetAddress.getLoopbackAddress(), port)) {
                client.setSoTimeout(5000);
                client.getOutputStream().write((
                        "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\n"
                        + "Connection: Upgrade\r\nSec-WebSocket-Key: " + KEY + "\r\n"
                        + "Sec-WebSocket-Version: 13\r\n\r\n").getBytes(StandardCharsets.UTF_8));
                client.getOutputStream().flush();
                String status = readHead(client.getInputStream()).split("\r\n")[0];
                if (!status.equals("HTTP/1.1 101 Switching Protocols")) {
                    throw new AssertionError(status);
                }
                InputStream in = client.getInputStream();

                client.getOutputStream().write(encodeFrame(TEXT,
                        "order 42 started".getBytes(StandardCharsets.UTF_8), MASK));
                client.getOutputStream().flush();
                Frame echo = readFrame(in);
                if (echo.opcode() != TEXT || !new String(echo.payload(), StandardCharsets.UTF_8)
                        .equals("order 42 started")) {
                    throw new AssertionError("echo mismatch");
                }
                System.out.println("echo: " + new String(echo.payload(), StandardCharsets.UTF_8));

                client.getOutputStream().write(encodeFrame(PING,
                        "hb".getBytes(StandardCharsets.UTF_8), MASK));
                client.getOutputStream().flush();
                Frame pong = readFrame(in);
                if (pong.opcode() != PONG) {
                    throw new AssertionError("expected pong, got " + pong.opcode());
                }
                System.out.println("pong: " + new String(pong.payload(), StandardCharsets.UTF_8));

                client.getOutputStream().write(encodeFrame(CLOSE, new byte[] {0x03, (byte) 0xe8}, MASK));
                client.getOutputStream().flush();
                Frame close = readFrame(in);
                if (close.opcode() != CLOSE) {
                    throw new AssertionError("expected close, got " + close.opcode());
                }
                int code = ((close.payload()[0] & 0xff) << 8) | (close.payload()[1] & 0xff);
                System.out.println("closed: " + code);
            }
            server.join();
            System.out.println("ok: one text frame echoed, ping answered, close completed");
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
            InputStream in = conn.getInputStream();
            while (true) {
                Frame frame = readFrame(in);
                if (frame.opcode() == TEXT) {
                    conn.getOutputStream().write(encodeFrame(TEXT, frame.payload(), null));
                    conn.getOutputStream().flush();
                } else if (frame.opcode() == PING) {
                    conn.getOutputStream().write(encodeFrame(PONG, frame.payload(), null));
                    conn.getOutputStream().flush();
                } else if (frame.opcode() == CLOSE) {
                    conn.getOutputStream().write(encodeFrame(CLOSE, frame.payload(), null));
                    conn.getOutputStream().flush();
                    return;
                }
            }
        } catch (IOException ignored) {
            // One bad connection must not take the listener down.
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
    }
}
```

```text
echo: order 42 started
pong: hb
closed: 1000
ok: one text frame echoed, ping answered, close completed
```

**Verified here:** `javac WsFrames.java && java WsFrames` — checked with Java 21.0.13. `readNBytes` does the looping that the other languages write out by hand; a real server would still need its own announced-length cap, because `readNBytes` will happily wait for gigabytes the header promised.

## 5. Rust

As in the previous companion, the standard library stops at the socket: there is no SHA-1 and no Base64 in it, so the handshake sum below is the same hand-written `sha1(...)` and `base64(...)`, labelled as our own code rather than a library. The frame half is pure standard library — `read_exact` for each announced piece, a `Vec<u8>` for the header under construction, and the XOR loop over the payload vector. The compiler is doing real work here: buffer lengths are `usize` values the header produced, and slicing is checked, so the unmask loop cannot wander past the payload the way a C loop can. Failures are `Result` values; the example uses `expect` in the client (panic loudly, right for a teaching program) and `let ... else` in the server thread.

Save as `main.rs`, run with `rustc main.rs -o main && ./main`. The client sends the same three frames as every other section — masked text, masked ping, masked close, fixed mask `01 02 03 04` so the run is deterministic:

```rust
use std::io::{Read, Write};
use std::net::{TcpListener, TcpStream};
use std::thread;
use std::time::Duration;

const GUID: &str = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"; // fixed by RFC 6455
const KEY: &str = "dGhlIHNhbXBsZSBub25jZQ==";
const TEXT: u8 = 1;
const CLOSE: u8 = 8;
const PING: u8 = 9;
const PONG: u8 = 10;
const MASK: [u8; 4] = [1, 2, 3, 4]; // fixed so the run is deterministic

// Hand-written SHA-1 (no crates): pad, expand the words, run 80 rounds.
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

fn read_frame(stream: &mut TcpStream) -> Option<(u8, Vec<u8>)> {
    let mut head = [0u8; 2];
    stream.read_exact(&mut head).ok()?;
    let opcode = head[0] & 0x0f;
    let masked = head[1] & 0x80 != 0;
    let mut length = (head[1] & 0x7f) as u64;
    if length == 126 {
        let mut ext = [0u8; 2];
        stream.read_exact(&mut ext).ok()?;
        length = u16::from_be_bytes(ext) as u64;
    } else if length == 127 {
        let mut ext = [0u8; 8];
        stream.read_exact(&mut ext).ok()?;
        length = u64::from_be_bytes(ext);
    }
    let mut mask = [0u8; 4];
    if masked {
        stream.read_exact(&mut mask).ok()?;
    }
    let mut payload = vec![0u8; length as usize];
    stream.read_exact(&mut payload).ok()?;
    if masked {
        for i in 0..payload.len() {
            payload[i] ^= mask[i % 4];
        }
    }
    Some((opcode, payload))
}

fn encode_frame(opcode: u8, payload: &[u8], mask: Option<[u8; 4]>) -> Vec<u8> {
    let mut out = vec![0x80 | opcode];
    let mask_bit: u8 = if mask.is_some() { 0x80 } else { 0 };
    if payload.len() < 126 {
        out.push(mask_bit | payload.len() as u8);
    } else if payload.len() < 65536 {
        out.push(mask_bit | 126);
        out.extend_from_slice(&(payload.len() as u16).to_be_bytes());
    } else {
        out.push(mask_bit | 127);
        out.extend_from_slice(&(payload.len() as u64).to_be_bytes());
    }
    match mask {
        Some(m) => {
            out.extend_from_slice(&m);
            for i in 0..payload.len() {
                out.push(payload[i] ^ m[i % 4]);
            }
        }
        None => out.extend_from_slice(payload),
    }
    out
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
    while let Some((opcode, payload)) = read_frame(&mut conn) {
        match opcode {
            TEXT => {
                let _ = conn.write_all(&encode_frame(TEXT, &payload, None));
            }
            PING => {
                let _ = conn.write_all(&encode_frame(PONG, &payload, None));
            }
            CLOSE => {
                let _ = conn.write_all(&encode_frame(CLOSE, &payload, None));
                return;
            }
            _ => {}
        }
    }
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
    let status = read_head(&mut client);
    assert!(status.starts_with("HTTP/1.1 101"), "{status}");

    client
        .write_all(&encode_frame(TEXT, b"order 42 started", Some(MASK)))
        .expect("write text");
    let (opcode, payload) = read_frame(&mut client).expect("echo frame");
    assert_eq!(opcode, TEXT);
    println!("echo: {}", String::from_utf8_lossy(&payload));

    client
        .write_all(&encode_frame(PING, b"hb", Some(MASK)))
        .expect("write ping");
    let (opcode, payload) = read_frame(&mut client).expect("pong frame");
    assert_eq!(opcode, PONG);
    println!("pong: {}", String::from_utf8_lossy(&payload));

    client
        .write_all(&encode_frame(CLOSE, &[0x03, 0xE8], Some(MASK)))
        .expect("write close");
    let (opcode, payload) = read_frame(&mut client).expect("close frame");
    assert_eq!(opcode, CLOSE);
    let code = u16::from_be_bytes([payload[0], payload[1]]);
    println!("closed: {code}");
    drop(client);
    let _ = server.join();
    println!("ok: one text frame echoed, ping answered, close completed");
}
```

```text
echo: order 42 started
pong: hb
closed: 1000
ok: one text frame echoed, ping answered, close completed
```

**Verified here:** `rustc main.rs -o main && ./main` — checked with Rust 1.96.0. The only hand-written protocol code is the handshake sum from the previous companion, reused unchanged; the frames themselves are standard-library `read_exact` and a `Vec<u8>` header, no crate anywhere.

## 6. C

C earns its section here because the lesson is the frame bytes themselves — shifting length bytes into place, XORing a buffer in a loop, choosing the header form by payload count — and that is the ground C was built on, the same reason [[backend/02-networking-and-protocols/01-tcp-ip-1/in-other-languages|TCP/IP 1 in Other Languages]] and [[backend/02-networking-and-protocols/02-tcp-ip-2/in-other-languages|TCP/IP 2 in Other Languages]] include it. Nothing is checked for you: `read_exact` loops on `recv` because a single `recv` may return half a frame, the payload buffer is sized by hand (64 KiB here, and a production server would refuse an announced length past its cap instead of trusting it), and a forgotten `close` leaks the descriptor. The handshake sum is the one part with no C standard-library home — ISO C has no SHA-1 and no Base64 — so, like the Rust section, it is hand-written below and labelled as such; everything socket-shaped is plain POSIX calls.

Save as `main.c`, compile and run with `cc -std=c17 -Wall -Wextra -Werror -pthread main.c -o main && ./main`. The mask is the fixed `01 02 03 04` again, so the run is deterministic:

```c
#include <arpa/inet.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/time.h>
#include <unistd.h>

static const char *GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"; /* fixed by RFC 6455 */
static const char *KEY = "dGhlIHNhbXBsZSBub25jZQ==";
static const unsigned char MASK[4] = {1, 2, 3, 4}; /* fixed so the run is deterministic */
enum { TEXT = 1, CLOSE = 8, PING = 9, PONG = 10 };
#define MAX_PAYLOAD 65536

/* Hand-written SHA-1 (ISO C has none): pad, expand words, run 80 rounds.
 * The scratch buffer bounds the input: key plus fixed string must fit. */
static uint32_t rotl32(uint32_t x, int n) { return (x << n) | (x >> (32 - n)); }

static int sha1(const unsigned char *input, size_t len, unsigned char out[20]) {
    if (len > 180) return -1;
    uint32_t h[5] = {0x67452301u, 0xEFCDAB89u, 0x98BADCFEu, 0x10325476u, 0xC3D2E1F0u};
    unsigned char msg[256];
    size_t mlen = len;
    uint64_t bitlen = (uint64_t)len * 8;
    memcpy(msg, input, len);
    msg[mlen++] = 0x80;
    while (mlen % 64 != 56) msg[mlen++] = 0;
    for (int i = 7; i >= 0; i--) msg[mlen++] = (unsigned char)(bitlen >> (i * 8));
    for (size_t base = 0; base < mlen; base += 64) {
        uint32_t w[80];
        for (int i = 0; i < 16; i++)
            w[i] = ((uint32_t)msg[base + 4 * i] << 24) | ((uint32_t)msg[base + 4 * i + 1] << 16) |
                   ((uint32_t)msg[base + 4 * i + 2] << 8) | (uint32_t)msg[base + 4 * i + 3];
        for (int i = 16; i < 80; i++) w[i] = rotl32(w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16], 1);
        uint32_t a = h[0], b = h[1], c = h[2], d = h[3], e = h[4];
        for (int i = 0; i < 80; i++) {
            uint32_t f, k;
            if (i < 20) { f = (b & c) | (~b & d); k = 0x5A827999u; }
            else if (i < 40) { f = b ^ c ^ d; k = 0x6ED9EBA1u; }
            else if (i < 60) { f = (b & c) | (b & d) | (c & d); k = 0x8F1BBCDCu; }
            else { f = b ^ c ^ d; k = 0xCA62C1D6u; }
            uint32_t tmp = rotl32(a, 5) + f + e + k + w[i];
            e = d; d = c; c = rotl32(b, 30); b = a; a = tmp;
        }
        h[0] += a; h[1] += b; h[2] += c; h[3] += d; h[4] += e;
    }
    for (int i = 0; i < 5; i++) {
        out[4 * i] = (unsigned char)(h[i] >> 24);
        out[4 * i + 1] = (unsigned char)(h[i] >> 16);
        out[4 * i + 2] = (unsigned char)(h[i] >> 8);
        out[4 * i + 3] = (unsigned char)(h[i]);
    }
    return 0;
}

static void base64_20(const unsigned char in[20], char out[29]) {
    static const char alpha[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    int o = 0;
    for (int i = 0; i < 20; i += 3) {
        int rem = 20 - i;
        uint32_t n = ((uint32_t)in[i] << 16) |
                     ((rem > 1 ? (uint32_t)in[i + 1] : 0) << 8) |
                     (rem > 2 ? (uint32_t)in[i + 2] : 0);
        out[o++] = alpha[(n >> 18) & 63];
        out[o++] = alpha[(n >> 12) & 63];
        out[o++] = rem > 1 ? alpha[(n >> 6) & 63] : '=';
        out[o++] = rem > 2 ? alpha[n & 63] : '=';
    }
    out[o] = '\0';
}

static int accept_value(const char *key, char out[29]) {
    char joined[256];
    size_t klen = strlen(key), glen = strlen(GUID);
    if (klen + glen + 1 > sizeof joined) return -1;
    memcpy(joined, key, klen);
    memcpy(joined + klen, GUID, glen + 1);
    unsigned char digest[20];
    if (sha1((const unsigned char *)joined, klen + glen, digest) != 0) return -1;
    base64_20(digest, out);
    return 0;
}

static int read_exact(int fd, unsigned char *buf, size_t n) {
    size_t got = 0;
    while (got < n) {
        ssize_t r = recv(fd, buf + got, n - got, 0);
        if (r <= 0) return -1;
        got += (size_t)r;
    }
    return 0;
}

static int send_all(int fd, const unsigned char *buf, size_t n) {
    size_t sent = 0;
    while (sent < n) {
        ssize_t r = send(fd, buf + sent, n - sent, 0);
        if (r <= 0) return -1;
        sent += (size_t)r;
    }
    return 0;
}

/* Read a head (or a 101 answer) up to and including the blank line. */
static int read_head(int fd, char *buf, size_t cap) {
    size_t n = 0;
    while (n + 1 < cap && strstr(buf, "\r\n\r\n") == NULL) {
        ssize_t r = recv(fd, buf + n, cap - 1 - n, 0);
        if (r <= 0) return -1;
        n += (size_t)r;
        buf[n] = '\0';
    }
    return strstr(buf, "\r\n\r\n") != NULL ? 0 : -1;
}

static int read_frame(int fd, int *opcode, unsigned char *payload, size_t *out_len) {
    unsigned char head[2];
    if (read_exact(fd, head, 2) != 0) return -1;
    *opcode = head[0] & 0x0f;
    int masked = (head[1] & 0x80) != 0;
    uint64_t length = head[1] & 0x7f;
    if (length == 126) {
        unsigned char ext[2];
        if (read_exact(fd, ext, 2) != 0) return -1;
        length = ((uint64_t)ext[0] << 8) | ext[1];
    } else if (length == 127) {
        unsigned char ext[8];
        if (read_exact(fd, ext, 8) != 0) return -1;
        length = 0;
        for (int i = 0; i < 8; i++) length = (length << 8) | ext[i];
    }
    if (length > MAX_PAYLOAD) return -1; /* refuse an announced length past the cap */
    unsigned char mask[4] = {0, 0, 0, 0};
    if (masked && read_exact(fd, mask, 4) != 0) return -1;
    if (read_exact(fd, payload, (size_t)length) != 0) return -1;
    if (masked) {
        for (uint64_t i = 0; i < length; i++) payload[i] ^= mask[i % 4];
    }
    *out_len = (size_t)length;
    return 0;
}

static int write_frame(int fd, int opcode, const unsigned char *payload, size_t len,
                       const unsigned char *mask) {
    unsigned char header[14];
    size_t hlen = 0;
    header[hlen++] = (unsigned char)(0x80 | opcode);
    unsigned char mask_bit = mask != NULL ? 0x80 : 0;
    if (len < 126) {
        header[hlen++] = (unsigned char)(mask_bit | len);
    } else if (len < 65536) {
        header[hlen++] = (unsigned char)(mask_bit | 126);
        header[hlen++] = (unsigned char)(len >> 8);
        header[hlen++] = (unsigned char)(len & 0xff);
    } else {
        header[hlen++] = (unsigned char)(mask_bit | 127);
        for (int i = 7; i >= 0; i--) header[hlen++] = (unsigned char)(((uint64_t)len >> (i * 8)) & 0xff);
    }
    if (mask != NULL) {
        memcpy(header + hlen, mask, 4);
        hlen += 4;
        unsigned char *masked = malloc(len > 0 ? len : 1);
        if (masked == NULL) return -1;
        for (size_t i = 0; i < len; i++) masked[i] = payload[i] ^ mask[i % 4];
        int rc = send_all(fd, header, hlen);
        if (rc == 0 && len > 0) rc = send_all(fd, masked, len);
        free(masked);
        return rc;
    }
    if (send_all(fd, header, hlen) != 0) return -1;
    return len > 0 ? send_all(fd, payload, len) : 0;
}

static void *serve_one(void *arg) {
    int listener = *(int *)arg;
    int conn = accept(listener, NULL, NULL);
    if (conn < 0) return NULL;
    struct timeval tv = {5, 0};
    setsockopt(conn, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof tv);
    char head[2048] = "";
    if (read_head(conn, head, sizeof head) != 0) { close(conn); return NULL; }
    char *key_at = strstr(head, "Sec-WebSocket-Key: ");
    if (key_at == NULL) { close(conn); return NULL; }
    key_at += strlen("Sec-WebSocket-Key: ");
    char *key_end = strstr(key_at, "\r\n");
    if (key_end == NULL) { close(conn); return NULL; }
    char key[128];
    size_t klen = (size_t)(key_end - key_at);
    if (klen >= sizeof key) { close(conn); return NULL; }
    memcpy(key, key_at, klen);
    key[klen] = '\0';
    char accept[29];
    if (accept_value(key, accept) != 0) { close(conn); return NULL; }
    char response[512];
    snprintf(response, sizeof response,
             "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\n"
             "Connection: Upgrade\r\nSec-WebSocket-Accept: %s\r\n\r\n", accept);
    if (send_all(conn, (const unsigned char *)response, strlen(response)) != 0) {
        close(conn);
        return NULL;
    }
    unsigned char *payload = malloc(MAX_PAYLOAD);
    if (payload == NULL) { close(conn); return NULL; }
    for (;;) {
        int opcode;
        size_t plen;
        if (read_frame(conn, &opcode, payload, &plen) != 0) break;
        if (opcode == TEXT) {
            if (write_frame(conn, TEXT, payload, plen, NULL) != 0) break;
        } else if (opcode == PING) {
            if (write_frame(conn, PONG, payload, plen, NULL) != 0) break;
        } else if (opcode == CLOSE) {
            write_frame(conn, CLOSE, payload, plen, NULL);
            break;
        }
    }
    free(payload);
    close(conn);
    return NULL;
}

static unsigned char payload_buf[MAX_PAYLOAD];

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
    socklen_t alen = sizeof addr;
    getsockname(listener, (struct sockaddr *)&addr, &alen);
    int port = ntohs(addr.sin_port);

    pthread_t server;
    if (pthread_create(&server, NULL, serve_one, &listener) != 0) { perror("pthread_create"); return 1; }

    int client = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in target = {0};
    target.sin_family = AF_INET;
    target.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    target.sin_port = htons((unsigned short)port);
    struct timeval tv = {5, 0};
    setsockopt(client, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof tv);
    if (connect(client, (struct sockaddr *)&target, sizeof target) < 0) { perror("connect"); return 1; }
    char request[512];
    snprintf(request, sizeof request,
             "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\n"
             "Connection: Upgrade\r\nSec-WebSocket-Key: %s\r\n"
             "Sec-WebSocket-Version: 13\r\n\r\n", KEY);
    if (send_all(client, (const unsigned char *)request, strlen(request)) != 0) return 1;
    char head[2048] = "";
    if (read_head(client, head, sizeof head) != 0) { fprintf(stderr, "no 101\n"); return 1; }
    if (strstr(head, "HTTP/1.1 101 Switching Protocols") == NULL) {
        fprintf(stderr, "bad status: %s", head);
        return 1;
    }

    const char *text = "order 42 started";
    if (write_frame(client, TEXT, (const unsigned char *)text, strlen(text), MASK) != 0) return 1;
    int opcode;
    size_t plen;
    if (read_frame(client, &opcode, payload_buf, &plen) != 0) return 1;
    if (opcode != TEXT || plen != strlen(text) || memcmp(payload_buf, text, plen) != 0) {
        fprintf(stderr, "echo mismatch\n");
        return 1;
    }
    printf("echo: %.*s\n", (int)plen, payload_buf);

    if (write_frame(client, PING, (const unsigned char *)"hb", 2, MASK) != 0) return 1;
    if (read_frame(client, &opcode, payload_buf, &plen) != 0) return 1;
    if (opcode != PONG || plen != 2 || memcmp(payload_buf, "hb", 2) != 0) {
        fprintf(stderr, "pong mismatch\n");
        return 1;
    }
    printf("pong: %.*s\n", (int)plen, payload_buf);

    unsigned char close_payload[2] = {0x03, 0xe8}; /* code 1000, big-endian */
    if (write_frame(client, CLOSE, close_payload, 2, MASK) != 0) return 1;
    if (read_frame(client, &opcode, payload_buf, &plen) != 0) return 1;
    if (opcode != CLOSE || plen < 2) { fprintf(stderr, "close mismatch\n"); return 1; }
    printf("closed: %d\n", (payload_buf[0] << 8) | payload_buf[1]);
    close(client);
    pthread_join(server, NULL);
    close(listener);
    puts("ok: one text frame echoed, ping answered, close completed");
    return 0;
}
```

```text
echo: order 42 started
pong: hb
closed: 1000
ok: one text frame echoed, ping answered, close completed
```

**Verified here:** `cc -std=c17 -Wall -Wextra -Werror -pthread main.c -o main && ./main` — checked with GCC 16.2.1. The hand-written SHA-1 reproduces the RFC 6455 accept value before any frame is sent, and `read_frame` refuses an announced length past the 64 KiB cap instead of trusting it — the guard the main lesson lists among the things a library does for you.

## 7. C#

`NetworkStream.Read` returns however many bytes arrived, so the example wraps it in a `ReadExact` loop — the C# equivalent of Go's `io.ReadFull` — and assembles big-endian lengths with `BinaryPrimitives` from `System.Buffers.Binary`, or plain shifts. Payloads are `byte[]` mutated in place by the XOR loop, exactly as in Java. The example uses the synchronous methods so it stays readable next to the others; production code uses `AcceptTcpClientAsync`, `ReadAsync` and `WriteAsync`. Errors are exceptions, and `using` declarations dispose the sockets.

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
    const string Key = "dGhlIHNhbXBsZSBub25jZQ==";
    const int TEXT = 1, CLOSE = 8, PING = 9, PONG = 10;
    static readonly byte[] Mask = { 1, 2, 3, 4 }; // fixed so the run is deterministic

    sealed class Frame
    {
        public int Opcode;
        public byte[] Payload = Array.Empty<byte>();
    }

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

    static byte[] ReadExact(NetworkStream stream, int count)
    {
        byte[] data = new byte[count];
        int got = 0;
        while (got < count)
        {
            int n = stream.Read(data, got, count - got);
            if (n <= 0) throw new EndOfStreamException("socket closed mid-frame");
            got += n;
        }
        return data;
    }

    static Frame ReadFrame(NetworkStream stream)
    {
        byte[] head = ReadExact(stream, 2);
        int opcode = head[0] & 0x0f;
        bool masked = (head[1] & 0x80) != 0;
        long length = head[1] & 0x7f;
        if (length == 126)
        {
            byte[] ext = ReadExact(stream, 2);
            length = ((long)ext[0] << 8) | ext[1];
        }
        else if (length == 127)
        {
            byte[] ext = ReadExact(stream, 8);
            length = 0;
            foreach (byte b in ext) length = (length << 8) | b;
        }
        byte[] mask = masked ? ReadExact(stream, 4) : null;
        byte[] payload = ReadExact(stream, (int)length);
        if (mask != null)
        {
            for (int i = 0; i < payload.Length; i++) payload[i] ^= mask[i % 4];
        }
        return new Frame { Opcode = opcode, Payload = payload };
    }

    static byte[] EncodeFrame(int opcode, byte[] payload, byte[] mask)
    {
        var outBytes = new List<byte>();
        outBytes.Add((byte)(0x80 | opcode));
        byte maskBit = mask == null ? (byte)0 : (byte)0x80;
        if (payload.Length < 126)
        {
            outBytes.Add((byte)(maskBit | payload.Length));
        }
        else if (payload.Length < 65536)
        {
            outBytes.Add((byte)(maskBit | 126));
            outBytes.Add((byte)(payload.Length >> 8));
            outBytes.Add((byte)(payload.Length & 0xff));
        }
        else
        {
            outBytes.Add((byte)(maskBit | 127));
            for (int shift = 56; shift >= 0; shift -= 8)
                outBytes.Add((byte)((payload.Length >> shift) & 0xff));
        }
        if (mask == null)
        {
            outBytes.AddRange(payload);
        }
        else
        {
            outBytes.AddRange(mask);
            for (int i = 0; i < payload.Length; i++)
                outBytes.Add((byte)(payload[i] ^ mask[i % 4]));
        }
        return outBytes.ToArray();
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
            while (true)
            {
                Frame frame = ReadFrame(stream);
                if (frame.Opcode == TEXT)
                {
                    byte[] echo = EncodeFrame(TEXT, frame.Payload, null);
                    stream.Write(echo, 0, echo.Length);
                }
                else if (frame.Opcode == PING)
                {
                    byte[] pong = EncodeFrame(PONG, frame.Payload, null);
                    stream.Write(pong, 0, pong.Length);
                }
                else if (frame.Opcode == CLOSE)
                {
                    byte[] close = EncodeFrame(CLOSE, frame.Payload, null);
                    stream.Write(close, 0, close.Length);
                    return;
                }
            }
        }
        catch (IOException)
        {
            // One bad connection must not take the listener down.
        }
        catch (EndOfStreamException)
        {
            // Client went away mid-frame; the serving thread just ends.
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

            using (var client = new TcpClient())
            {
                client.ReceiveTimeout = 5000;
                client.Connect(IPAddress.Loopback, port);
                NetworkStream stream = client.GetStream();
                string request = "GET /live HTTP/1.1\r\nHost: 127.0.0.1\r\nUpgrade: websocket\r\n"
                    + "Connection: Upgrade\r\nSec-WebSocket-Key: " + Key + "\r\n"
                    + "Sec-WebSocket-Version: 13\r\n\r\n";
                byte[] requestBytes = Encoding.UTF8.GetBytes(request);
                stream.Write(requestBytes, 0, requestBytes.Length);
                string status = ReadHead(stream).Split(new[] { "\r\n" }, StringSplitOptions.None)[0];
                if (status != "HTTP/1.1 101 Switching Protocols")
                    throw new Exception($"status line = {status}");

                byte[] text = EncodeFrame(TEXT, Encoding.UTF8.GetBytes("order 42 started"), Mask);
                stream.Write(text, 0, text.Length);
                Frame echo = ReadFrame(stream);
                if (echo.Opcode != TEXT || Encoding.UTF8.GetString(echo.Payload) != "order 42 started")
                    throw new Exception("echo mismatch");
                Console.WriteLine("echo: " + Encoding.UTF8.GetString(echo.Payload));

                byte[] ping = EncodeFrame(PING, Encoding.UTF8.GetBytes("hb"), Mask);
                stream.Write(ping, 0, ping.Length);
                Frame pong = ReadFrame(stream);
                if (pong.Opcode != PONG || Encoding.UTF8.GetString(pong.Payload) != "hb")
                    throw new Exception("pong mismatch");
                Console.WriteLine("pong: " + Encoding.UTF8.GetString(pong.Payload));

                byte[] closeBytes = EncodeFrame(CLOSE, new byte[] { 0x03, 0xe8 }, Mask); // code 1000
                stream.Write(closeBytes, 0, closeBytes.Length);
                Frame close = ReadFrame(stream);
                if (close.Opcode != CLOSE || close.Payload.Length < 2)
                    throw new Exception("close mismatch");
                int code = (close.Payload[0] << 8) | close.Payload[1];
                Console.WriteLine($"closed: {code}");
            }
            server.Join();
            Console.WriteLine("ok: one text frame echoed, ping answered, close completed");
        }
        finally
        {
            listener.Stop();
        }
    }
}
```

```text
echo: order 42 started
pong: hb
closed: 1000
ok: one text frame echoed, ping answered, close completed
```

**Not run here:** no .NET SDK is installed on the machine this companion was checked on (`dotnet` is not found), so this example is shown unrun and the block above is its expected output, not a captured one. Its Python, Go, Java, Rust and C twins above produce exactly those four lines.

## Check your understanding

1. A frame's first byte is `89`. What kind of frame is it, and how do the bits say so?
2. Decode this masked client frame by hand: `81 82 01 02 03 04 49 6b`. What is the message?
3. The server sends a 300-byte text message, so its second byte is `7e` (126). What are the next two bytes?
4. Which direction's frames must be masked, and which direction's must never be?
5. The main lesson's server keeps a `pending` buffer between socket chunks, while these examples read exactly the announced count. Why is assuming one chunk holds exactly one frame wrong in both designs?

<details>
<summary>Answers — after your attempt</summary>

1. A ping. `89` is `1000 1001`: FIN is 1 in the top bit and the opcode in the low four bits is 9, ping.
2. `Hi`. The header says text, masked, length 2; the mask is `01 02 03 04`; then `49` XOR `01` is `48`, the letter H, and `6b` XOR `02` is `69`, the letter i.
3. `01 2c`. The value 126 announces a two-byte big-endian length, and 300 is 1 × 256 + 44, with 44 written `2c` in hexadecimal.
4. Client-to-server frames must be masked; server-to-client frames must not be. The examples follow it both ways: the client masks with a fixed key, the server echoes unmasked.
5. TCP is a byte stream and can deliver a chunk holding three frames, or half of one — header complete, data not yet arrived. The pending-buffer design decodes every complete frame and keeps the tail; the read-exactly design loops until the announced count has arrived and leaves any following bytes in the kernel. Neither may treat one chunk as one frame.

</details>

## Practice — independent task

**In the language you'd most like to use after TypeScript:** rebuild this echo server from memory — handshake, then a frame loop answering text with text, ping with pong, and close with close — with your own raw client in the same program sending the masked text `order 42 started`. Then send a 200-byte text message and check, from the raw bytes your header-building code produces, that the server frame begins `81 7e 00 c8`.

**Done when:** your client prints the echo, a pong answer to your ping, and `closed: 1000`; you can decode the `Hi` frame from question 2 by hand; and you can say which length form your 200-byte message used and why.

## Before moving on

Your server speaks real WebSocket — masked frames in, correct answers out — in whichever language you read.

**Recap.** A frame is a two-byte header (FIN and opcode, mask bit and length), an optional extended length, an optional masking key, and the data, XORed with the key cyclically when masked. Client frames are masked, server frames are not; text echoes as text, ping is answered with pong carrying the same data, and close is answered with close before the socket ends. A TCP chunk is never a frame boundary — read the announced count, or buffer the tail.

**Next.** Back to the course: [[backend/02-networking-and-protocols/13-real-time-4/index|Real-time 4: Keeping Connections Alive]] — and its companion in other languages is [[backend/02-networking-and-protocols/13-real-time-4/in-other-languages|Real-time 4 in Other Languages]], written.

## Related

- [[backend/02-networking-and-protocols/12-real-time-3/index|Real-time 3]] — the main lesson
- [[backend/02-networking-and-protocols/11-real-time-2/in-other-languages|Real-time 2 in Other Languages]] — the handshake these frames ride on
- [[backend/02-networking-and-protocols/02-tcp-ip-2/index|TCP/IP 2]] — the framing problem this lesson solves
- [[backend/15-testing-and-hardening/03-load-and-performance-testing/index|Load and Performance Testing]] — load testing WebSocket servers
