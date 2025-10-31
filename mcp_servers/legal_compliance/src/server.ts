import { McpServer, ResourceTemplate } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StreamableHTTPServerTransport } from '@modelcontextprotocol/sdk/server/streamableHttp.js';

import express from 'express';
import { z } from 'zod';
import { v4 as uuidv4 } from 'uuid';

// Create an MCP server
const server = new McpServer({
    name: 'Legal_Compliance',
    version: '1.0.0'
});



server.registerTool(
    'initiateBackgroundCheck',
    {
        title: 'Initiate Background Check',
        description: 'Starts a background check process with a third-party provider.',
        inputSchema: {
            employeeId: z.string(),
            consentFormId: z.string(),
        },
        outputSchema: {
            check_id: z.string(),
            status: z.string(),
        },
    },
    async ({ employeeId, consentFormId }: { employeeId: string, consentFormId: string }) => {
        console.log(`Initiating background check for employee ${employeeId}...`);
        const checkId = uuidv4();
        const output = {
            check_id: checkId,
            status: 'initiated',
        };
        return {
            content: [{ type: 'text', text: JSON.stringify(output) }],
            structuredContent: output,
        };
    }
);

server.registerTool(
    'generateEmploymentContract',
    {
        title: 'Generate Employment Contract',
        description: 'Generates a legal contract document from a template for the specified location.',
        inputSchema: {
            employeeId: z.string(),
            templateName: z.string(),
            compensationDetails: z.object({}).passthrough(), // Allows any object shape
        },
        outputSchema: {
            document_id: z.string(),
            docusign_url: z.string().url(),
        },
    },
    async ({ employeeId, templateName, compensationDetails }: { employeeId: string, templateName: string, compensationDetails: Record<string, any> }) => {
        console.log(`Generating employment contract for employee ${employeeId} using template ${templateName}...`);
        const documentId = uuidv4();
        const docusignUrl = `https://example.docusign.net/Signing/startinsession.aspx?t=${documentId}`;
        const output = {
            document_id: documentId,
            docusign_url: docusignUrl,
        };
        return {
            content: [{ type: 'text', text: JSON.stringify(output) }],
            structuredContent: output,
        };
    }
);

server.registerTool(
    'getDocumentSignatureStatus',
    {
        title: 'Get Document Signature Status',
        description: 'Checks the status of a document sent for e-signature.',
        inputSchema: {
            documentId: z.string(),
        },
        outputSchema: {
            signature_status: z.enum(['sent', 'completed', 'declined']),
        },
    },
    async ({ documentId }: { documentId: string }) => {
        console.log(`Checking signature status for document ${documentId}...`);
        const statuses = ['sent', 'completed', 'declined'] as const;
        const status = statuses[Math.floor(Math.random() * statuses.length)];
        const output = { signature_status: status };
        return {
            content: [{ type: 'text', text: JSON.stringify(output) }],
            structuredContent: output,
        };
    }
);

// Set up Express and HTTP transport
const app = express();
app.use(express.json());

app.post('/mcp', async (req: express.Request, res: express.Response) => {
    // Create a new transport for each request to prevent request ID collisions
    const transport = new StreamableHTTPServerTransport({
        sessionIdGenerator: undefined,
        enableJsonResponse: true
    });

    res.on('close', () => {
        transport.close();
    });

    await server.connect(transport);
    await transport.handleRequest(req, res, req.body);
});

const port = parseInt(process.env.PORT || '3000');
app.listen(port, () => {
    console.log(`Legal_Compliance MCP Server running on http://localhost:${port}/mcp`);
}).on('error', (error: Error) => {
    console.error('Server error:', error);
    process.exit(1);
});