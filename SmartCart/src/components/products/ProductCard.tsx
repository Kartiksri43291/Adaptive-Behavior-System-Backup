import React from 'react';
import { StarIcon } from 'lucide-react';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';

export interface Product {
  title: string;
  price: string;
  discount: string;
  product_url: string;
  image_link: string;
  description?: string;
  rating: string;
  source?: string;
  category?: string;
}

interface ProductCardProps {
  product: Product;
  index?: number;
}

const ProductCard: React.FC<ProductCardProps> = ({ product, index = 0 }) => {
  const {
    title,
    price,
    discount,
    product_url,
    image_link,
    rating,
    category,
  } = product;

  const animationDelay = `${index * 100}ms`;

  // Parse price and discount
  const numericPrice = parseInt(String(price).replace(/[^\d]/g, ""));
  const numericDiscount = parseInt(String(discount).replace(/[^\d]/g, ""));
  
  const originalPrice = isNaN(numericDiscount)
    ? undefined
    : Math.round(numericPrice / (1 - numericDiscount / 100));

  const ratingFloat = parseFloat(rating);

  return (
    <div
      className="bg-white rounded-xl overflow-hidden border hover:shadow-md transition-all cursor-pointer flex flex-col"
      style={{ animationDelay }}
      onClick={() => window.open(product_url, '_blank')}
    >
      <div className="relative">
        {/* Product image */}
        <div className="w-full h-48 bg-white flex items-center justify-center overflow-hidden">
          <img
            src={image_link}
            alt={title}
            className="max-h-full max-w-full object-contain transition-transform duration-500 hover:scale-105"
          />
        </div>

        {/* Top left badge */}
        <div className="absolute top-2 left-2">
          <Badge className="bg-blue-600 text-white text-xs font-bold px-2 py-1 rounded-full">
            Flipkart
          </Badge>
        </div>

        {/* Top right badge */}
        {discount && (
          <div className="absolute top-2 right-2">
            <Badge className="bg-red-500 text-white text-xs font-bold px-2 py-1 rounded-full">
              {discount}% OFF
            </Badge>
          </div>
        )}
      </div>

      {/* Product details */}
      <div className="p-4 flex flex-col gap-2">
        {category && (
          <p className="text-xs text-gray-500 capitalize">{category}</p>
        )}
        <h3 className="font-medium text-gray-900 line-clamp-3">{title}</h3>

        {/* Rating */}
        {rating && !isNaN(ratingFloat) && (
          <div className="flex items-center text-yellow-500">
            {[...Array(5)].map((_, i) => (
              <StarIcon
                key={i}
                className={`h-4 w-4 ${
                  i < Math.floor(ratingFloat) ? 'text-yellow-400' : 'text-gray-300'
                }`}
                fill={i < Math.floor(ratingFloat) ? 'currentColor' : 'none'}
              />
            ))}
            <span className="text-xs text-gray-500 ml-1">({rating})</span>
          </div>
        )}

        {/* Price */}
        <div className="flex items-center space-x-2">
          <span className="font-semibold text-gray-900">₹{numericPrice}</span>
          {originalPrice && (
            <span className="text-sm text-gray-500 line-through">₹{originalPrice}</span>
          )}
        </div>

        {/* Add to Cart Button */}
        <Button className="w-full bg-violet-500 text-white font-medium hover:bg-violet-600" disabled>
          Buy Now
        </Button>
      </div>
    </div>
  );
};

export default ProductCard;
