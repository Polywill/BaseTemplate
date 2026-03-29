const path = require('path');

const frontendRoot = path.join(__dirname, 'frontend');

/**
 * Run ESLint with fixes only on staged files under frontend/.
 */
module.exports = {
  'frontend/**/*.{ts,html}': (files) => {
    if (files.length === 0) {
      return [];
    }
    const relativePaths = files.map((file) => path.relative(frontendRoot, file));
    const args = relativePaths.map((p) => JSON.stringify(p)).join(' ');
    return `cd frontend && npx eslint --fix ${args}`;
  },
};
