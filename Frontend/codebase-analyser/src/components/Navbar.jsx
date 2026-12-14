import "./Navbar.css"

function Navbar(){
    return (
        <nav className="navbar">

      {/* Logo */}
      <div className="navbar-logo">
        <h2>Codebase Graph</h2>
      </div>

      {/* Navigation Links */}
      <div className="navbar-links">
        <a href="/">Home</a>
        <a href="/repository">Repositories</a>
        <a href="/about">About</a>
      </div>

      {/* Right Section */}
      <div className="navbar-actions">
        <a
          href="https://github.com"
          target="_blank"
          rel="noopener noreferrer"
        >
          GitHub
        </a>

        <div className="profile-icon">
          N
        </div>
      </div>

    </nav>
    );
}

export default Navbar;