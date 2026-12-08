const fs = require('fs');

class BraveCDP {
    constructor(port = 9222) {
        this.port = port;
        this.msgId = 1;
        this.callbacks = new Map();
        this.eventListeners = new Map();
    }

    async connect() {
        const versionRes = await fetch(`http://127.0.0.1:${this.port}/json/version`).then(r => r.json());
        const wsUrl = versionRes.webSocketDebuggerUrl;

        this.ws = new WebSocket(wsUrl);
        await new Promise((resolve, reject) => {
            this.ws.addEventListener('open', resolve);
            this.ws.addEventListener('error', reject);
        });

        this.ws.addEventListener('message', (event) => {
            try {
                const data = JSON.parse(event.data);
                if (data.id && this.callbacks.has(data.id)) {
                    const cb = this.callbacks.get(data.id);
                    this.callbacks.delete(data.id);
                    if (data.error) cb.reject(new Error(JSON.stringify(data.error)));
                    else cb.resolve(data.result);
                } else if (data.method) {
                    const listeners = this.eventListeners.get(data.method) || [];
                    for (const l of listeners) l(data.params);
                }
            } catch (err) {
                console.error('CDP parse error:', err);
            }
        });
    }

    send(method, params = {}, sessionId = undefined) {
        return new Promise((resolve, reject) => {
            const id = this.msgId++;
            this.callbacks.set(id, { resolve, reject });
            const payload = { id, method, params };
            if (sessionId) payload.sessionId = sessionId;
            this.ws.send(JSON.stringify(payload));
        });
    }

    on(method, callback) {
        if (!this.eventListeners.has(method)) this.eventListeners.set(method, []);
        this.eventListeners.get(method).push(callback);
    }

    async attach(targetId) {
        const res = await this.send('Target.attachToTarget', { targetId, flatten: true });
        return res.sessionId;
    }

    async detach(sessionId) {
        await this.send('Target.detachFromTarget', { sessionId });
    }

    async evaluate(sessionId, expression, awaitPromise = false) {
        const res = await this.send('Runtime.evaluate', {
            expression,
            awaitPromise,
            returnByValue: true
        }, sessionId);
        if (res && res.result) {
            return res.result.value !== undefined ? res.result.value : res.result;
        }
        return null;
    }

    close() {
        if (this.ws) this.ws.close();
    }
}

async function verifyBraveSessions() {
    console.log('=== Checking Brave Vault Sessions ===');

    try {
        const cdp1 = new BraveCDP(9223);
        await cdp1.connect();
        const targets1 = await cdp1.send('Target.getTargets');
        const redditPage1 = targets1.targetInfos.find(t => t.type === 'page' && t.url.includes('reddit.com/user/Account_Beta')) ||
                            targets1.targetInfos.find(t => t.type === 'page' && t.url.includes('reddit.com'));
        if (redditPage1) {
            const sId = await cdp1.attach(redditPage1.targetId);
            const status1 = await cdp1.evaluate(sId, `(() => ({
                user: 'Account_Beta',
                port: 9223,
                title: document.title,
                url: window.location.href,
                isLoggedIn: !document.body.innerText.includes('Log In')
            }))()`);
            console.log('[Account 1 - Account_Beta]:', status1);
            await cdp1.detach(sId);
        }
        cdp1.close();
    } catch (e) {
        console.error('[Account 1 Error]:', e.message);
    }

    try {
        const cdp2 = new BraveCDP(9222);
        await cdp2.connect();
        const targets2 = await cdp2.send('Target.getTargets');
        const redditPage2 = targets2.targetInfos.find(t => t.type === 'page' && t.url.includes('reddit.com/user/Account_Archived')) ||
                            targets2.targetInfos.find(t => t.type === 'page' && t.url.includes('reddit.com'));
        if (redditPage2) {
            const sId = await cdp2.attach(redditPage2.targetId);
            const status2 = await cdp2.evaluate(sId, `(() => ({
                user: 'Account_Archived',
                port: 9222,
                title: document.title,
                url: window.location.href,
                isLoggedIn: !document.body.innerText.includes('Log In')
            }))()`);
            console.log('[Account 2 - Account_Archived]:', status2);
            await cdp2.detach(sId);
        }
        cdp2.close();
    } catch (e) {
        console.error('[Account 2 Error]:', e.message);
    }
}

if (require.main === module) {
    verifyBraveSessions().then(() => {
        setTimeout(() => process.exit(0), 100);
    });
}

module.exports = { BraveCDP, verifyBraveSessions };
