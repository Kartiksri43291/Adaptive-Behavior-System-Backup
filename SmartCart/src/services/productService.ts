import axios from 'axios';
import { Product } from '@/components/products/ProductCard';
import { Category } from '@/components/products/CategoryCard';

// Mock product images (fallback)
const productImages = [
  'https://images.unsplash.com/photo-1542291026-7eec264c27ff',
  'https://images.unsplash.com/photo-1523275335684-37898b6baf30',
  'https://images.unsplash.com/photo-1546868871-7041f2a55e12',
  'https://images.unsplash.com/photo-1585386959984-a4155224a1ad',
  'https://images.unsplash.com/photo-1505740420928-5e560c06d30e',
  'https://images.unsplash.com/photo-1572635196237-14b3f281503f',
  'https://images.unsplash.com/photo-1503602642458-232111445657',
  'https://images.unsplash.com/photo-1560343090-f0409e92791a',
  'https://images.unsplash.com/photo-1600080972464-8e5f35f63d08',
  'https://images.unsplash.com/photo-1625772452859-1c03d5bf1137',
  'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f',
  'https://images.unsplash.com/photo-1555487505-8603a1a69755',
];

// Mock category images (unchanged)
const categoryImages = [
  'https://images.unsplash.com/photo-1483985988355-763728e1935b',
  'https://images.unsplash.com/photo-1505740420928-5e560c06d30e',
  'https://images.unsplash.com/photo-1491553895911-0055eca6402d',
  'https://images.unsplash.com/photo-1526947425960-945c6e72858f',
  'https://images.unsplash.com/photo-1581539250439-c96689b516dd',
  'https://images.unsplash.com/photo-1523275335684-37898b6baf30',
];

// Mock product categories (unchanged)
const categories = ['Electronics', 'Fashion', 'Home & Kitchen', 'Beauty', 'Sports', 'Books'];

// Generate a random product (unchanged - fallback)
const generateProduct = (id: number): Product => {
  const price = Math.floor(Math.random() * 900) + 100;
  const discount = Math.random() > 0.7 ? Math.floor(Math.random() * 30) + 10 : 0;
  const originalPrice = discount ? Math.round(price / (1 - discount / 100)) : undefined;
  const rating = (Math.random() * 2 + 3).toFixed(1);
  const numReviews = Math.floor(Math.random() * 500) + 1;
  const category = categories[Math.floor(Math.random() * categories.length)];
  const isNew = Math.random() > 0.8;
  const isTrending = Math.random() > 0.85;

  return {
    id: `prod-${id}`,
    name: `Product ${id} - ${['Premium', 'Essential', 'Classic', 'Modern', 'Deluxe'][Math.floor(Math.random() * 5)]} ${category} Item`,
    price,
    originalPrice,
    image: `${productImages[id % productImages.length]}?w=500&h=500&fit=crop`,
    rating: parseFloat(rating),
    numReviews,
    category,
    isNew,
    isTrending,
    discount,
  };
};

// Generate mock categories (unchanged)
const generateCategory = (id: number): Category => {
  return {
    id: `cat-${id}`,
    name: categories[id % categories.length],
    image: `${categoryImages[id % categoryImages.length]}?w=500&h=500&fit=crop`,
    productCount: Math.floor(Math.random() * 100) + 20,
  };
};

// Generate mock products (unchanged - fallback)
const mockProducts = Array.from({ length: 50 }, (_, i) => generateProduct(i + 1));
const mockCategories = Array.from({ length: 6 }, (_, i) => generateCategory(i));

// Simulate API delay (unchanged)
const delay = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

export const productService = {

  getFeaturedProducts: async (): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/products');
      // Return first 8 products as featured (you can customize as needed)
      return response.data.slice(0, 8);
    } catch (error) {
      console.error('Failed to fetch featured products from backend:', error);
      await delay(1000);
      return mockProducts.slice(0, 8);
    }
  },

  // Get AI recommendations — keep your current backend call, fallback unchanged
  getAiRecommendations: async (): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/api/ai-recommendations');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch AI recommendations from backend:', error);
      await delay(800);
      return mockProducts.slice(8, 14);
    }
  },


  // ✅ Get "You Might Like" products
  getYouMightLike: async (): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/api/you-might-like');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch "You Might Like" products from backend:', error);
      await delay(1000);
      // return mockProducts.slice(0, 10);  // fallback
    }
  },

 
  // Get popular products — return FULL pool for frontend flipping
  getPopularProducts: async (): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>(
        'http://localhost:8000/products'
      );

      // Return ALL products sorted by rating
      return response.data.sort(
        (a, b) => Number(b.rating) - Number(a.rating)
      );

    } catch (error) {
      console.error(
        'Failed to fetch popular products from backend:',
        error
      );

      await delay(1200);

      return mockProducts.sort(
        (a, b) => b.rating - a.rating
      );
    }
  },

  // Get trending products — fetch all and filter client-side
  getTrendingProducts: async (): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/products');
      return response.data.filter(p => p.isTrending).slice(0, 6);
    } catch (error) {
      console.error('Failed to fetch trending products from backend:', error);
      await delay(900);
      return mockProducts.slice(22, 28).filter(p => p.isTrending);
    }
  },

  // Get product by ID — fetch single product from backend or fallback
  getProductById: async (id: string): Promise<Product | undefined> => {
    try {
      const response = await axios.get<Product>(`http://localhost:8000/products/${id}`);
      return response.data;
    } catch (error) {
      console.error(`Failed to fetch product ${id} from backend:`, error);
      await delay(600);
      return mockProducts.find(p => p.id === id);
    }
  },

  // Search products — fetch all and filter client-side
  searchProducts: async (query: string): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/products');
      return response.data.filter(
        p =>
          p.name.toLowerCase().includes(query.toLowerCase()) ||
          p.category.toLowerCase().includes(query.toLowerCase())
      );
    } catch (error) {
      console.error('Failed to search products from backend:', error);
      await delay(800);
      return mockProducts.filter(
        p =>
          p.name.toLowerCase().includes(query.toLowerCase()) ||
          p.category.toLowerCase().includes(query.toLowerCase())
      );
    }
  },

  // Get featured categories — unchanged (still mock)
  getFeaturedCategories: async (): Promise<Category[]> => {
    await delay(700);
    return mockCategories;
  },

  // Get similar products — fetch all and filter client-side
  getSimilarProducts: async (productId: string): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/products');
      const product = response.data.find(p => p.id === productId);
      if (!product) return response.data.slice(28, 34);

      return response.data
        .filter(p => p.id !== productId && p.category === product.category)
        .slice(0, 6);
    } catch (error) {
      console.error('Failed to fetch similar products from backend:', error);
      await delay(1000);
      const product = mockProducts.find(p => p.id === productId);
      if (!product) return mockProducts.slice(28, 34);

      return mockProducts
        .filter(p => p.id !== productId && p.category === product.category)
        .slice(0, 6);
    }
  },




  // Fetch "You Might Like" products from backend or fallback to mock data
  getYouMightLikeProducts: async (): Promise<Product[]> => {
    try {
      const response = await axios.get<Product[]>('http://localhost:8000/api/you-might-like');
      return response.data;
    } catch (error) {
      console.error('Failed to fetch "You Might Like" products from backend:', error);
      await delay(1000);
      return mockProducts.slice(0, 10);  // fallback to some mock products
    }
  }

};
