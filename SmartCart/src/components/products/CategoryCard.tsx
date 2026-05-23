import React from 'react';
import { Link } from 'react-router-dom';

export interface Category {
  id: string;
  name: string;
  image: string;
  productCount: number;
}

interface CategoryCardProps {
  category: Category;
  index?: number;
}

const CategoryCard: React.FC<CategoryCardProps> = ({ category, index = 0 }) => {
  const { id, name, image, productCount } = category;
  
  // Animation delay based on index to stagger animations
  const animationDelay = `${index * 100}ms`;
  
  return (
    <Link
      to={`/categories/${id}`}
      className="block group relative overflow-hidden rounded-lg aspect-square card-hover"
      style={{ animationDelay }}
    >
      {/* Background Image */}
      <div className="absolute inset-0">
        <img 
          src={image} 
          alt={name} 
          className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
        />
        <div className="absolute inset-0 bg-black opacity-40 group-hover:opacity-30 transition-opacity" />
      </div>
      
      {/* Content */}
      <div className="relative h-full flex flex-col justify-end p-6">
        <h3 className="text-white font-semibold text-xl mb-1 drop-shadow-md">
          {name}
        </h3>
        <p className="text-white/80 text-sm">
          {productCount} products
        </p>
      </div>
    </Link>
  );
};

export default CategoryCard;
