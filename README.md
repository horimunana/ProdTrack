# Features

- User Profiles: Extend Django’s User model with additional fields (name, phone, role).

- Categories & Types: Organize products into categories and track movement types (In/Out).

- Products: Store product details, pricing, and creator information.

- Stock Movements: Track product inflows and outflows with timestamps and responsible users.

- Current Stock: Maintain real-time stock levels for each product.

# Data Models

- Profile → User details (name, phone, role).

- Categories → Product categories (e.g., Electronics, Clothing).

- Type → Movement type (In or Out).

- Product → Product details (name, description, price, category).

- Movement_product → Records of product movements (who, what, when).

- Current_stock → Tracks available quantity of each product.
