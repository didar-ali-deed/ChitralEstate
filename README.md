# ChitralEstate

ChitralEstate is a full-stack real-estate web application prototype built with **React, Vite, Redux Toolkit, Tailwind CSS, Node.js, Express, and MongoDB**. The repository currently contains a React client and an Express API with basic account registration and sign-in flows.

The project is structured as a starting point for a property marketplace, but the checked-in implementation is not yet a complete listing or transaction platform. In particular, the current home, about, and profile pages are placeholders, and the API currently exposes basic authentication routes plus a simple test route.

## Current functionality

### Frontend

- React 18 single-page application.
- Client-side routing with React Router.
- Sign-up and sign-in forms.
- Redux Toolkit state for sign-in status.
- Vite development server with a proxy for `/api` requests to the Express server.

### Backend

- Express API running on port `3000`.
- MongoDB connection through Mongoose.
- User model with username, email, password hash, and timestamps.
- Registration endpoint that hashes passwords with bcryptjs.
- Sign-in endpoint that verifies credentials and issues a JWT in an HTTP-only cookie.
- Basic API test endpoint.

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | React 18, Vite |
| Routing | React Router |
| State management | Redux Toolkit, React Redux, Redux Persist |
| Styling | Tailwind CSS |
| Backend | Node.js, Express 4 |
| Database | MongoDB, Mongoose |
| Authentication | bcryptjs, JSON Web Token |
| Development | Nodemon, ESLint |

## Repository layout

```text
ChitralEstate/
├── api/
│   ├── controllers/   # Authentication and user handlers
│   ├── models/        # Mongoose schemas
│   ├── routes/        # Express API routes
│   ├── utils/         # Shared error utilities
│   └── index.js       # API entry point
├── client/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── redux/
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── package.json       # Backend scripts and dependencies
└── package-lock.json
```

## Requirements

- Node.js and npm.
- A MongoDB database (local instance or hosted cluster).
- A modern web browser.

## Run locally

### 1. Clone and install backend dependencies

```bash
git clone https://github.com/didar-ali-deed/ChitralEstate.git
cd ChitralEstate
npm install
```

### 2. Configure environment variables

Create a root-level `.env` file:

```dotenv
MONGO=mongodb://127.0.0.1:27017/chitralestate
JWT_SECRET=replace_with_a_long_random_secret
```

Use a strong, unique secret in development and production. Never commit the real `.env` file or expose the JWT secret in client-side code.

### 3. Start the API

```bash
npm run dev
```

The API listens on [http://localhost:3000](http://localhost:3000).

Available routes in the current implementation:

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/auth/signup` | Create a user account |
| `POST` | `/api/auth/signin` | Verify credentials and issue an authentication cookie |
| `GET` | `/api/user/test` | Basic API connectivity check |

### 4. Install and start the frontend

Open a second terminal:

```bash
cd client
npm install
npm run dev
```

Vite prints the local development URL (normally [http://localhost:5173](http://localhost:5173)). Its development proxy forwards `/api` requests to the backend at `http://localhost:3000`.

### 5. Build the frontend

From the `client/` directory:

```bash
npm run build
npm run preview
```

## Important implementation notes

This README reflects the code currently present in the repository rather than planned features:

- The home, about, and profile page components currently render placeholder content.
- The API does not yet expose property listing, search, filtering, image upload, booking, or payment endpoints.
- The current sign-in and sign-up UI should be reviewed before deployment. For example, password fields should use password input types and form controls should have proper validation.
- The authentication implementation should be hardened before production use, including input validation, duplicate-account handling, secure cookie settings, CSRF considerations, rate limiting, and consistent API response formats.
- The server currently uses a fixed port in its entry point; production deployment should use environment-based configuration and an appropriate process manager.

Do not treat this prototype as production-ready authentication or a live real-estate marketplace.

## Roadmap

- Complete property listing creation, editing, and removal.
- Add listing discovery, filters, and detail pages.
- Add image upload with file validation and storage controls.
- Implement protected routes and robust session handling.
- Add automated API and frontend tests.
- Document deployment, database migrations/backup strategy, and production configuration.

## License

The root `package.json` declares ISC. Review the repository and dependency licenses before redistributing the project.
