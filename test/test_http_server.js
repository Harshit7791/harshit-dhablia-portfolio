const http = require('http');
const fs = require('fs');
const path = require('path');

const PORT = 4321;
const rootDir = path.resolve(__dirname, '..');

const server = http.createServer((req, res) => {
  let reqPath = req.url.split('?')[0];
  if (reqPath === '/') reqPath = '/index.html';
  if (reqPath.endsWith('/')) reqPath += 'index.html';

  let filePath = path.join(rootDir, reqPath);
  if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
    filePath = path.join(filePath, 'index.html');
  }
  if (!fs.existsSync(filePath) && fs.existsSync(filePath + '.html')) {
    filePath = filePath + '.html';
  }

  if (fs.existsSync(filePath) && fs.statSync(filePath).isFile()) {
    const ext = path.extname(filePath);
    const contentTypes = {
      '.html': 'text/html',
      '.css': 'text/css',
      '.js': 'application/javascript',
      '.json': 'application/json'
    };
    res.writeHead(200, { 'Content-Type': contentTypes[ext] || 'text/plain' });
    res.end(fs.readFileSync(filePath));
  } else {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Not Found');
  }
});

server.listen(PORT, async () => {
  console.log(`Server listening on port ${PORT}`);

  const urls = [
    '/',
    '/skills/',
    '/skills',
    '/contributions/',
    '/contributions',
    '/projects/',
    '/projects',
    '/education-achievements/',
    '/education-achievements',
    '/contact/',
    '/contact',
    '/assets/css/style.css',
    '/assets/js/main.js'
  ];

  let failed = false;

  for (const u of urls) {
    await new Promise((resolve) => {
      http.get(`http://localhost:${PORT}${u}`, (resp) => {
        let data = '';
        resp.on('data', chunk => data += chunk);
        resp.on('end', () => {
          if (resp.statusCode === 200 && data.length > 0) {
            console.log(`✓ HTTP 200 OK (${data.length} bytes): ${u}`);
          } else {
            console.error(`✗ HTTP ${resp.statusCode}: ${u}`);
            failed = true;
          }
          resolve();
        });
      }).on('error', (err) => {
        console.error(`✗ Error on ${u}: ${err.message}`);
        failed = true;
        resolve();
      });
    });
  }

  server.close(() => {
    console.log('\nHTTP server test complete.');
    process.exit(failed ? 1 : 0);
  });
});
